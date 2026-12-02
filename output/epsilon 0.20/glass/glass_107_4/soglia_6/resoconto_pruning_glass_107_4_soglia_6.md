# Potatura semantica delle RFD — glass_107_4, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_107_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 3079 |
| RFD rimosse | 2684 |
| Riduzione | 46.6% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 3079 |
| Cluster con più di una RFD | 832 |
| Cluster da una sola RFD | 2247 |
| RFD con donor set vuoto (non fuse) | 1643 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.50x |

## Lettura del risultato

La riduzione è 46.6% (2684 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 832 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 4 regole; rappresentante scelta: #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4946 | `Ba <- (K<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | 3 | 138 | 0.3259 | 0.0986 | sbilanciata (somma distanze 0.3259 contro 0.1949) |
| 4954 | `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | 3 | 149 | 0.1949 | 0.0000 | **rappresentante** |
| 5009 | `Ba <- (Al<=0.6, Ca<=3, K<=0.1, Type<=0) [RHS<=1]` | 4 | 135 | 0.2040 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #5009 ha 4 attributi LHS contro 3 di #4954, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Type, soglia RHS=0. Cluster di 13 regole; rappresentante scelta: #5637 `Type <- (ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 5637 | `Type <- (ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0]` | 4 | 3 | 0.0000 | 0.0000 | **rappresentante** |
| 5642 | `Type <- (ID<=4, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=0]` | 4 | 3 | 0.0000 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 5651 | `Type <- (ID<=6, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0]` | 4 | 6 | 1.1667 | 0.0000 | sbilanciata (somma distanze 1.1667 contro 0.0000) |
| 5754 | `Type <- (Al<=0.5, ID<=4, Mg<=0, Na<=0.6) [RHS<=0]` | 4 | 7 | 1.2857 | 0.0000 | sbilanciata (somma distanze 1.2857 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #5637 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #5754 (1.2857). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.6 | #83 `Mg <- (Al<=0, Ca<=0, K<=0, Si<=0) [RHS<=0.6]` | #82, #84, #85, #86, #87, #88, #89, #91, #93, #95, #96, #97, #98, #99, #100, #101, #102, #105 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Mg, soglia 0.6 | #90 `Mg <- (Ca<=0, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #92, #94, #103 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #107 `Mg <- (Al<=0, ID<=6, Na<=0) [RHS<=0.5]` | #108, #109, #110, #111, #114, #115, #116, #122, #123, #124, #125, #127, #130, #137, #138, #144, #147, #148, #149, #150, #151, #152, #154, #156, #157, #158, #161, #162, #166, #167, #169, #178, #179, #180, #186, #188, #193, #194, #195, #197, #200, #203 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.5 | #112 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #117, #132, #164, #168, #170, #172, #174 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #113 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #129, #139, #153 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #191 `Mg <- (ID<=1, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #118 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #190 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #119, #135 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #128 `Mg <- (Ca<=0, ID<=6, Na<=0.2, Si<=0.5) [RHS<=0.5]` | #120, #121, #133, #136, #143, #163, #192 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.5 | #131 `Mg <- (Ca<=2, ID<=1, Na<=0.6, Si<=0.3) [RHS<=0.5]` | #134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #177 `Mg <- (Ca<=0, Na<=0, Si<=0) [RHS<=0.5]` | #140, #145, #160, #183, #187, #189, #201 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #141 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.2) [RHS<=0.5]` | #146, #165, #182, #202 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #171 `Mg <- (Al<=0.6, ID<=2, K<=0, Na<=0.6, Si<=0.5) [RHS<=0.5]` | #142, #173 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #159 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #181 `Mg <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.5]` | #204 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #185 `Mg <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #207 `Mg <- (ID<=6, K<=0, Na<=0) [RHS<=0.4]` | #205, #206, #208, #209, #210, #211, #212, #213, #214, #215, #216, #217, #218, #219, #221, #223, #224, #226, #228, #239 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #230 `Mg <- (Al<=0.6, ID<=2, K<=0, Na<=0.6, Si<=0.3) [RHS<=0.4]` | #222, #240 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #225 `Mg <- (Fe<=0, ID<=1, Si<=0.1) [RHS<=0.4]` | #233, #238 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #237 `Mg <- (Ca<=4, ID<=2, Na<=0) [RHS<=0.4]` | #229 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #246 `Mg <- (ID<=1, Si<=0) [RHS<=0.3]` | #242, #243, #244, #247, #248, #249, #250, #251, #252, #253, #254, #255, #256, #257, #258, #261, #264, #265, #271, #272, #278, #282, #287, #292, #296, #300, #306, #324 | condizione ridondante × 28 |
| RHS=Mg, soglia 0.3 | #273 `Mg <- (ID<=1, Na<=0) [RHS<=0.3]` | #259, #262, #270, #279, #283, #290, #294, #297, #301, #321 | condizione ridondante × 10 |
| RHS=Mg, soglia 0.3 | #260 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #276, #291, #302, #303, #318, #319 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #263 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #293, #304 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #266 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #298 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #267 `Mg <- (ID<=1, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #277, #281, #286, #308, #311, #314 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #269 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #274 `Mg <- (Fe<=0, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #280, #284, #288, #295, #309, #312, #315 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #325 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #275 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #307 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #285, #289, #310, #313 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.3 | #320 `Mg <- (Al<=0.3, ID<=1, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #299 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #384 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #326, #327, #352 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #330 `Mg <- (Ca<=0, ID<=5, K<=0, Na<=0) [RHS<=0.2]` | #328, #332, #334, #336, #338, #340, #342, #344, #346, #356, #361, #363, #365, #388 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.2 | #380 `Mg <- (ID<=1, Na<=0.5, Si<=0) [RHS<=0.2]` | #329, #331, #333, #335, #337, #339, #341, #343, #345, #347, #348, #349, #351, #353, #354, #355, #360, #362, #364, #366, #367, #368, #369, #370, #371, #372, #373, #374, #375, #377, #378, #379, #381, #383, #385, #386, #387, #389, #391, #392 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.2 | #350 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #357, #358, #359, #376, #394 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.2 | #382 `Mg <- (Al<=0.5, ID<=2, Na<=0, Si<=0.5) [RHS<=0.2]` | #390 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #395 `Mg <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #396, #397, #398, #399, #400, #402, #403, #404, #405, #406, #407, #408, #409, #410, #411, #412, #413, #414, #415, #416, #417, #418, #419, #420, #421, #422, #423, #424, #425, #426, #427, #428, #429, #430, #431, #432, #433, #434, #435, #436, #437, #438, #439, #440, #441, #442, #443, #445, #446, #447, #449, #451, #452, #453, #454, #455, #456, #458 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.1 | #444 `Mg <- (Al<=0.5, ID<=1, Na<=0, Si<=0.5) [RHS<=0.1]` | #457, #459 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #448 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0 | #460 `Mg <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #461, #462, #463, #464, #465, #466, #467, #468, #469 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #502 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #471, #475, #478, #542, #543, #545, #546, #607, #626, #627, #656, #663 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #526 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #472, #477, #479 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #529 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #476, #481 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #590 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #494, #501, #522 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #587 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #495, #500, #507, #523, #576, #613, #654, #676 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #499 `Al <- (ID<=2, K<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #505, #575, #621, #646, #702 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #532 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #503, #544, #606, #623, #669, #687, #712, #714 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #506 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #622, #653, #673 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #509 `Al <- (Ca<=2, ID<=5, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #555, #579, #674, #688 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #512 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #660, #681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #520 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #548, #549 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #652 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #527, #530, #562 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #531 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #667, #715 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #533 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #592 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #588 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #541, #556, #557, #611 | condizione ridondante × 4 |
| RHS=Al, soglia 0.6 | #564 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #550, #668, #699, #713 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #558 `Al <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.1, Type<=0) [RHS<=0.6]` | #567 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #586 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #612 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #601 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #602 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #615, #685, #693, #700 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #609 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #657, #658 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #691 `Al <- (Ba<=0, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #624 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #647 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #659 `Al <- (ID<=6, K<=0, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #682 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #819 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #723, #726, #742, #778, #783, #786, #790, #818, #821, #831, #834, #839, #846, #850, #855, #870, #912 | condizione ridondante × 17 |
| RHS=Al, soglia 0.5 | #740 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #744, #774 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #741 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.5]` | #752, #758, #764, #775, #878, #889, #891 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #743 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #812, #862, #880 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #903 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #748, #789, #830, #851, #884, #895, #913 | condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #755 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #756, #879, #885 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #759 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #867, #877 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #827 `Al <- (Ca<=2, ID<=6, Na<=0.2, Si<=0) [RHS<=0.5]` | #766, #770, #838, #843, #872, #873, #875, #899, #901 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #767 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #869, #894 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #797 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #811 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #828 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #844, #871, #882, #887, #897, #902, #914 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #854 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Mg<=0.1, Si<=0.4) [RHS<=0.5]` | #911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #865 `Al <- (ID<=5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #892 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #915 `Al <- (ID<=1, K<=0, Mg<=0.1, Si<=0.2, Type<=0) [RHS<=0.4]` | #921, #964, #965, #973, #996, #1027 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #937 `Al <- (ID<=6, K<=0.3, Na<=0.2, Si<=0) [RHS<=0.4]` | #943, #976, #978, #981, #985, #1002 | condizione ridondante × 6 |
| RHS=Al, soglia 0.4 | #944 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #974, #1003 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #945 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #990 `Al <- (ID<=2, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #1010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #1038 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #1062, #1067, #1068 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #1044 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #1065, #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #1167 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #1172, #1174, #1180 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #1168 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1175, #1181 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #1169 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #1184, #1185, #1186, #1188, #1192, #1194, #1200, #1207, #1210 | condizione ridondante × 9 |
| RHS=Si, soglia 0.6 | #1205 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #1208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #1222 `Si <- (Al<=0.2, Ba<=0, ID<=6, Mg<=0.4, Na<=0) [RHS<=0.5]` | #1217, #1225, #1245, #1248, #1257, #1263, #1278, #1281 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Si, soglia 0.5 | #1229 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #1237, #1238, #1247, #1252, #1269 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #1314 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0) [RHS<=0.4]` | #1294, #1295, #1297, #1299, #1304, #1305, #1306, #1310, #1311, #1312, #1319, #1325 | condizione ridondante × 12 |
| RHS=K, soglia 0.6 | #1620 `K <- (Ba<=0, ID<=5, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1366, #1622, #1772 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1368 `K <- (Al<=0.6, ID<=2, Na<=0.2) [RHS<=0.6]` | #1418 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1896 `K <- (Ca<=2, ID<=2, Na<=0.4) [RHS<=0.6]` | #1369, #1897 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1524, #1892 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1525 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #1371, #1427 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1537 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1372, #1374, #1527, #1693 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1528 `K <- (Al<=0.2, Ca<=2, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1373, #1745 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1542 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1375, #1615, #1694, #1695 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1468 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #1376, #1379, #1699 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1432 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #1377, #1495, #1504, #1529, #1641, #1645 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1652 `K <- (Al<=0.6, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1378, #1889 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1394 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1380, #1409, #1460, #1710 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1381 `K <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1423, #1426, #1814 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1708 `K <- (Ca<=1, Mg<=0.6, Na<=0) [RHS<=0.6]` | #1382, #1393, #1429, #1431, #1451, #1518, #1629, #1768, #1775, #1784, #1846, #1879 | condizione ridondante × 9; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1663 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #1384, #1702 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1386 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1618 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1466 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #1387, #1545, #1558, #1735, #1806, #1888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1388 `K <- (Ba<=0, ID<=3, Mg<=0.6, Si<=0.3) [RHS<=0.6]` | #1655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1389 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #1778, #1836 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1390 `K <- (Ba<=0, ID<=2, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1740 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1392 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #1428, #1597, #1692, #1701 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1464 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #1395, #1406, #1413, #1416, #1417, #1437, #1454, #1459, #1461, #1480, #1489, #1505, #1519, #1561, #1605, #1661, #1662, #1664, #1665, #1679, #1680, #1683, #1700, #1703, #1716, #1718, #1737, #1742, #1743, #1749, #1751, #1752, #1790, #1800, #1808, #1815, #1827, #1834, #1898 | condizione ridondante × 38; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1396 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #1445, #1511, #1515, #1569, #1591, #1758 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1398 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #1414, #1438, #1439, #1465, #1486, #1521, #1522, #1557, #1572, #1594, #1598, #1602, #1732, #1734, #1756, #1760, #1762, #1765, #1766, #1767, #1799, #1821, #1822, #1837, #1838, #1839, #1845, #1852, #1895 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=K, soglia 0.6 | #1399 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1724 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1585 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #1401, #1736 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1586 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #1402 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1738 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #1403, #1719, #1817 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1407 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1546 `K <- (Ca<=1, ID<=3, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1410, #1658 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1411 `K <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.1) [RHS<=0.6]` | #1616 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1825 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #1412, #1490, #1491, #1492, #1666, #1802 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1419 `K <- (Al<=0, Ba<=1, Ca<=2, Na<=0.5, Type<=4) [RHS<=0.6]` | #1421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1791 `K <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=4) [RHS<=0.6]` | #1420 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1507 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1422, #1425 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1424 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #1552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1433 `K <- (Al<=0.6, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #1500, #1741 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1435 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #1499, #1887 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1436 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #1513, #1606, #1682, #1776, #1809, #1869 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1624 `K <- (Ba<=1, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1441, #1874 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1443 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1471, #1580, #1792 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1446 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1798 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1709 `K <- (Ca<=0, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1447, #1450, #1455, #1712, #1847 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1448 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1855 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1449 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1863 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1456 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1573 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #1458, #1493 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1750 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #1462, #1494, #1830 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1467 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #1501, #1728 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1759 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #1469, #1534, #1797 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1472 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1475 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #1583, #1783 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1796 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1476, #1578, #1579, #1590 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1636 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #1479, #1589, #1603, #1761, #1794 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1600 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #1485, #1571 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1604 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #1487, #1588 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1639 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #1488 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1497 `K <- (Al<=0.6, ID<=3, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1498 `K <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #1613 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1503 `K <- (Al<=0.6, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.6) [RHS<=0.6]` | #1730 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1506 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #1555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1508 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #1551, #1868 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1509 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1553, #1900 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1810 `K <- (Ca<=0, ID<=6, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1514, #1520, #1722, #1764, #1785, #1818 | sbilanciata × 4; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1516 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1526 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #1826 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1543 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1530, #1617, #1619 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1538 `K <- (Ca<=2, ID<=6, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1531, #1532, #1539, #1696, #1698 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1867 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1533, #1853 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1841 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #1535, #1711 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1536 `K <- (Al<=0.2, Mg<=0.6, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1644 `K <- (Al<=0.5, ID<=3, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1540, #1646 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1541 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #1647, #1886 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1544 `K <- (Ca<=1, ID<=5, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1547 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1697 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1774 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #1549, #1721 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1550 `K <- (Al<=0, Ba<=1, Ca<=2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1592 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1554, #1576 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1816 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.6) [RHS<=0.6]` | #1562, #1706 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1563 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.6, Type<=4) [RHS<=0.6]` | #1565, #1705 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1568 `K <- (Al<=0.6, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #1599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1763 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #1575, #1779, #1795 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1859 `K <- (Al<=0.5, Ca<=3, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #1577, #1670, #1780 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1865 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1581, #1674, #1781, #1862 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1582 `K <- (Al<=0.3, Ca<=3, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #1782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1812 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1584, #1805, #1807 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1596 `K <- (Ba<=1, Na<=0, Si<=0.5, Type<=0) [RHS<=0.6]` | #1757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1850 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #1601 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1609 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1611 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1612, #1614 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1621 `K <- (Ba<=0, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1714 `K <- (Ba<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #1625 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1626 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1672, #1860 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1628 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1857 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1631 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1675, #1731 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1632 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #1671, #1856 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1640 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1676, #1901 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1771 `K <- (Ba<=1, Ca<=4, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1642, #1643 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1891 `K <- (Ba<=1, ID<=6, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1648, #1654, #1890 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1651 `K <- (Al<=0.6, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #1885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1653 `K <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #1893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1656 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #1727, #1894 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1667 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1729 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1668 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1673 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #1861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1873 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1677, #1866 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1678 `K <- (Al<=0, Ca<=2, Na<=0.4, Type<=4) [RHS<=0.6]` | #1820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1704 `K <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=0.6]` | #1681, #1753, #1899 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1687 `K <- (Al<=0.6, Ba<=0, ID<=5, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1691 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.6, Na<=0.3) [RHS<=0.6]` | #1688, #1690, #1746 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1723 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #1725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1733 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1787 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1748 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #1744, #1833, #1835 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1747 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #1824, #1829, #1832 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1773 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1789 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #1811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1831 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #1801 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1803 `K <- (Al<=0.6, Mg<=0.6, Si<=0, Type<=4) [RHS<=0.6]` | #1843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1871 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1854 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1876 `K <- (Al<=0.6, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1864 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1902 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #1918, #1931, #1970, #1973, #2038 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #1903 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #1909, #1941, #1968, #1981, #2039, #2049 | condizione ridondante × 6 |
| RHS=K, soglia 0.5 | #1905 `K <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0.5]` | #1926, #1927, #1930, #1972, #2047 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #2050 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #1906, #1991, #2031, #2048 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #1913 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #1907, #1911, #1912, #1917, #1920, #1921, #1922, #1924, #1925, #1928, #1929, #1932, #1934, #1935, #1936, #1938, #1942, #1943, #1944, #1945, #1946, #1952, #1954, #1955, #1956, #1958, #1966, #1971, #1974, #1976, #1977, #1980, #1983, #1984, #1987, #1994, #1995, #1997, #1999, #2005, #2010, #2015, #2017, #2042, #2046, #2052, #2053, #2054 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.5 | #1908 `K <- (Al<=0.1, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #1978, #1989, #2021 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #1910 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #1953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1916 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #1961, #2012, #2019, #2025, #2035 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #2043 `K <- (Al<=0.6, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1919, #1992, #1996, #2020, #2032 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1939 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #1975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1940 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #2029 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1948 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0.5]` | #1951, #2027, #2033 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #1949 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2024, #2036 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1950 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #2026, #2034 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1957 `K <- (Al<=0.1, Ba<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=0.5]` | #2000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1969 `K <- (Al<=0, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=0.5]` | #2040, #2041 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #2051 `K <- (Ca<=0, ID<=6, Na<=0.2) [RHS<=0.5]` | #1982, #1988, #1998, #2004, #2007, #2014, #2022 | condizione ridondante × 7 |
| RHS=K, soglia 0.5 | #1986 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #1993, #2002, #2011, #2030, #2045 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.4 | #2055 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #2131, #2145, #2192 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #2056 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #2112, #2123, #2184 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #2057 `K <- (Al<=0, ID<=6, Na<=0.1) [RHS<=0.4]` | #2058, #2061, #2064, #2070, #2072, #2075, #2080, #2082, #2084, #2086, #2088, #2089, #2092, #2094, #2096, #2098, #2101, #2105, #2108, #2111, #2115, #2116, #2120, #2124, #2125, #2127, #2128, #2129, #2130, #2142, #2149, #2150, #2154, #2158, #2160, #2164, #2170, #2176, #2178, #2185, #2186, #2187, #2188, #2194, #2198, #2199 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #2059 `K <- (Al<=0.6, ID<=2, Na<=0) [RHS<=0.4]` | #2062, #2071, #2073, #2079, #2081, #2083, #2085, #2087, #2091, #2093, #2095, #2097, #2099, #2104, #2107, #2113, #2119, #2122, #2136, #2151, #2157, #2159, #2166, #2175, #2177, #2181, #2200 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #2060 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #2138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2063 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #2133, #2134, #2146, #2147 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #2114 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #2065, #2068 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #2196 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2066, #2190 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #2090 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.6, Si<=0.6) [RHS<=0.4]` | #2189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2102 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #2172, #2179 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #2144 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0) [RHS<=0.4]` | #2117, #2165, #2180, #2191, #2195 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #2121 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #2193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2155 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #2173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #2282 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #2201, #2203, #2204, #2207, #2208, #2210, #2211, #2213, #2215, #2216, #2217, #2219, #2223, #2224, #2226, #2227, #2228, #2229, #2230, #2231, #2233, #2234, #2236, #2237, #2238, #2243, #2246, #2251, #2253, #2254, #2260, #2261, #2262, #2264, #2265, #2268, #2275, #2276, #2277, #2280, #2281, #2289, #2291, #2292, #2296, #2297, #2300, #2301, #2302, #2303 | condizione ridondante × 50 |
| RHS=K, soglia 0.3 | #2202 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #2212, #2225 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #2299 `K <- (Al<=0.6, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2205, #2220, #2221, #2244, #2263, #2283, #2284, #2290, #2293, #2294 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=K, soglia 0.3 | #2235 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #2239, #2255, #2266 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #2242 `K <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.5) [RHS<=0.3]` | #2245 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #2304 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #2305, #2306, #2308, #2311, #2314, #2318, #2320, #2324, #2333, #2335, #2339, #2341, #2342, #2344, #2347, #2353, #2354, #2363, #2365, #2369, #2370, #2371, #2379, #2382, #2384, #2386, #2388, #2391, #2400, #2413, #2419, #2426, #2433, #2437, #2452, #2453, #2454, #2455, #2456, #2457, #2459, #2461, #2462, #2464, #2465, #2466, #2469, #2471, #2472, #2473, #2476 | condizione ridondante × 48; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #2307 `K <- (Al<=0.6, ID<=1, Na<=0) [RHS<=0.2]` | #2310, #2313, #2315, #2319, #2322, #2325, #2326, #2328, #2329, #2331, #2334, #2336, #2337, #2338, #2340, #2343, #2345, #2346, #2350, #2351, #2352, #2355, #2357, #2358, #2359, #2361, #2364, #2366, #2374, #2381, #2389, #2392, #2396, #2401, #2404, #2408, #2411, #2418, #2423, #2432, #2436, #2440, #2444, #2451, #2463, #2475 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #2323 `K <- (Ca<=1, ID<=6, Mg<=0, Na<=0.1) [RHS<=0.2]` | #2316, #2332, #2447 | condizione ridondante × 3 |
| RHS=K, soglia 0.2 | #2474 `K <- (Ca<=0, ID<=6, Na<=0) [RHS<=0.2]` | #2372, #2380, #2383, #2385, #2387, #2390, #2393, #2398, #2399, #2403, #2406, #2410, #2417, #2422, #2430, #2435, #2439, #2443, #2446, #2448, #2470 | condizione ridondante × 21 |
| RHS=K, soglia 0.2 | #2428 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #2373, #2375 | condizione ridondante × 2 |
| RHS=K, soglia 0.2 | #2395 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #2402, #2405, #2409, #2414, #2420, #2427, #2434, #2438, #2442, #2445, #2449 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.2 | #2460 `K <- (Al<=0.4, ID<=5, Na<=0.3, Si<=0) [RHS<=0.2]` | #2467, #2468 | condizione ridondante × 2 |
| RHS=K, soglia 0.1 | #2477 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #2478, #2480, #2483, #2484, #2486, #2489, #2492, #2493, #2494, #2495, #2496, #2507, #2512, #2515, #2522, #2524, #2526, #2539, #2541, #2549, #2557, #2564, #2573, #2575, #2577, #2579 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.1 | #2567 `K <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0) [RHS<=0.1]` | #2502, #2505, #2506 | condizione ridondante × 3 |
| RHS=K, soglia 0.1 | #2511 `K <- (Ca<=2, ID<=1, Na<=0, Si<=0.6) [RHS<=0.1]` | #2517, #2523, #2525, #2527, #2540, #2547, #2553, #2563, #2572, #2576, #2578, #2580 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=K, soglia 0 | #2583 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #2584, #2586, #2587, #2588, #2590, #2591, #2592, #2594, #2596, #2597, #2603, #2609, #2610, #2613, #2614, #2616, #2618, #2624, #2626, #2627, #2628, #2629, #2631, #2632 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2634 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6) [RHS<=6]` | #2681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2662 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #2635, #2667, #2686, #2699 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #2636 `Ca <- (Mg<=0.6, Na<=0.3) [RHS<=6]` | #2677 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2637 `Ca <- (Al<=0.6, K<=0.1, Si<=0.6) [RHS<=6]` | #2683, #2692 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2689 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #2638, #2650 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2641 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #2640, #2643 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #2642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #2644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2645 `Ca <- (ID<=6, K<=0.5, Si<=0.6) [RHS<=6]` | #2698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2646 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #2653, #2680 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #2648 `Ca <- (Ba<=0, K<=0, Si<=0.6) [RHS<=6]` | #2660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2654 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #2655 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2659 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #2690 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2668 `Ca <- (Ba<=0, Na<=0.6, Si<=0.6) [RHS<=6]` | #2676 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2670 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.6) [RHS<=6]` | #2688 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2673 `Ca <- (Mg<=0.6, Type<=2) [RHS<=6]` | #2672, #2675 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #2700 `Ca <- (Na<=0.6, Si<=0.6, Type<=1) [RHS<=6]` | #2678 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2696 `Ca <- (Al<=0.4, K<=0.4, Si<=0.6, Type<=4) [RHS<=6]` | #2684, #2685, #2695 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #2701 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #2741, #2809 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #2702 `Ca <- (Al<=0.6, ID<=4, Na<=0.4) [RHS<=5]` | #2774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2703 `Ca <- (Al<=0.4, ID<=4, Na<=0.6) [RHS<=5]` | #2776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2804 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #2704, #2777 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2737 `Ca <- (ID<=5, Na<=0.2) [RHS<=5]` | #2705, #2775 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2752 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #2706, #2760, #2825 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2751 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #2708 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2813 `Ca <- (Al<=0, Si<=0.3) [RHS<=5]` | #2709 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2780 `Ca <- (Mg<=0.6, Na<=0.3, Type<=2) [RHS<=5]` | #2713, #2726, #2781, #2782 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2823 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2772 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.6) [RHS<=5]` | #2715, #2759, #2824 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2717 `Ca <- (Mg<=0.6, Na<=0) [RHS<=5]` | #2753, #2756 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2718 `Ca <- (Al<=0.2, K<=0.6, Si<=0) [RHS<=5]` | #2719, #2721 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #2724 `Ca <- (Mg<=0.6, Si<=0.5, Type<=2) [RHS<=5]` | #2723, #2768, #2796 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #2798 `Ca <- (K<=0.6, Na<=0.6, Si<=0.2) [RHS<=5]` | #2725, #2761 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2765 `Ca <- (Al<=0.4, ID<=6, Si<=0.5) [RHS<=5]` | #2727, #2766 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2729 `Ca <- (Al<=0.5, K<=0.6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2730, #2785 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2731 `Ca <- (Al<=0.5, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=5]` | #2786, #2790 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2732 `Ca <- (Al<=0.4, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2733 `Ca <- (Al<=0.4, Ba<=0, Na<=0) [RHS<=5]` | #2740, #2792 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #2770 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #2735, #2739 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2748 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #2805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2749 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #2811 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2754 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #2799, #2827 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2755 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=5]` | #2779, #2788 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2763 `Ca <- (Ba<=0, Na<=0.4, Si<=0.4) [RHS<=5]` | #2802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2769 `Ca <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=5]` | #2797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2784 `Ca <- (Al<=0.1, Mg<=0.6, Type<=4) [RHS<=5]` | #2803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2807 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #2812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2817 `Ca <- (Al<=0.4, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #2814, #2816 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2833 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #2899 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2944 `Ca <- (Na<=0.1, Si<=0.2, Type<=4) [RHS<=4]` | #2834, #2874, #2918 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #2835 `Ca <- (Al<=0, Na<=0.6, Si<=0.4) [RHS<=4]` | #2856, #2939 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2836 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.3) [RHS<=4]` | #2841 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2839 `Ca <- (Mg<=0.6, Si<=0.5, Type<=1) [RHS<=4]` | #2912 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2876 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.1) [RHS<=4]` | #2840, #2858 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2868 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2842, #2894, #2906 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2896 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #2844, #2853, #2916 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2897 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=4) [RHS<=4]` | #2845, #2913, #2926 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #2846 `Ca <- (Al<=0.1, K<=0.2, Na<=0.6, Si<=0.4) [RHS<=4]` | #2855, #2877 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2921 `Ca <- (K<=0, Na<=0.6, Si<=0.5) [RHS<=4]` | #2848 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2849 `Ca <- (K<=0.4, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2850, #2879, #2880, #2901, #2923 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2919 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #2851 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2920 `Ca <- (K<=0, Na<=0.4, Si<=0.6) [RHS<=4]` | #2852 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2854 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.3) [RHS<=4]` | #2859, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2857 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=4]` | #2883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2865 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #2871, #2941 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2867 `Ca <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=4]` | #2925 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2936 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=4]` | #2870, #2924, #2928, #2937 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2872 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2873 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #2917, #2943 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2905 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.6, Type<=2) [RHS<=4]` | #2881, #2907, #2931 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #2884 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #2885, #2940 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2888 `Ca <- (ID<=4, K<=0.3, Na<=0.3) [RHS<=4]` | #2890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2898 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #2938 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2900 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #2914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2933 `Ca <- (Al<=0.1, Na<=0) [RHS<=4]` | #2908 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2947 `Ca <- (Al<=0, ID<=6, Na<=0.6) [RHS<=3]` | #3055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2950 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #2948, #3115 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3182 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2949, #2951, #3077, #3113, #3116, #3159, #3184 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2953 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #2973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2956 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #2962, #3197 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3041 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.1) [RHS<=3]` | #2957, #3043 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2960 `Ca <- (Al<=0.6, Mg<=0.2, Na<=0.1) [RHS<=3]` | #3096, #3098 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2961 `Ca <- (ID<=4, K<=0.6, Si<=0.2) [RHS<=3]` | #3152 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3056 `Ca <- (Al<=0.4, ID<=2, Si<=0.5) [RHS<=3]` | #2963, #3089 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2964 `Ca <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=3]` | #3095, #3166, #3167 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #2965 `Ca <- (ID<=6, K<=0.4, Si<=0.3) [RHS<=3]` | #3092, #3162, #3192 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3153 `Ca <- (ID<=3, Si<=0.3, Type<=0) [RHS<=3]` | #2966, #3014, #3104 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2967 `Ca <- (ID<=6, K<=0.5, Si<=0.2) [RHS<=3]` | #3011, #3102 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2970 `Ca <- (Mg<=0.6, Si<=0, Type<=2) [RHS<=3]` | #3058, #3061, #3120, #3149, #3172, #3174, #3175 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #2971 `Ca <- (Mg<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #2992 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3024 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #2972, #3186 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3200 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.2, Si<=0.6) [RHS<=3]` | #2974 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3203 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #2975 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3198 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #2978 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2982 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #2979, #2981, #2983 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #2980 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3144 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2984 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5) [RHS<=3]` | #2986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3147 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #2989 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3037 `Ca <- (Al<=0.6, Ba<=0, ID<=6, Si<=0.3) [RHS<=3]` | #2991 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2993 `Ca <- (K<=0.6, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #3001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2995 `Ca <- (K<=0.6, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #2994, #3156 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2996 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #3070 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2997 `Ca <- (K<=0.6, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #3028 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2998 `Ca <- (K<=0.6, Na<=0.6, Si<=0.1, Type<=0) [RHS<=3]` | #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3002 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #2999, #3003, #3065, #3074, #3131, #3150 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3000 `Ca <- (K<=0.6, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #3026, #3158 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3004 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #3130 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3080 `Ca <- (ID<=6, Mg<=0.6, Si<=0.6) [RHS<=3]` | #3005, #3081, #3101, #3103 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #3087 `Ca <- (ID<=6, Mg<=0.2, Na<=0.2) [RHS<=3]` | #3007 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3163 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Si<=0.6) [RHS<=3]` | #3008, #3038, #3093, #3193 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #3194 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #3012 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3013 `Ca <- (ID<=6, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #3105 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3025 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #3018 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3126 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3019, #3190 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3022 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #3178 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3063 `Ca <- (Al<=0.3, K<=0.6, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3027, #3071 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3030 `Ca <- (Al<=0.3, Ba<=0, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #3029, #3064 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3122 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #3031 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3032 `Ca <- (Al<=0, Ba<=0, Na<=0.6, Si<=0.5, Type<=1) [RHS<=3]` | #3207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3033 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #3072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3034 `Ca <- (Al<=0.2, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3164 `Ca <- (Al<=0.2, ID<=6, K<=0.6, Si<=0.5) [RHS<=3]` | #3039, #3094, #3165 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #3042 `Ca <- (K<=0.6, Mg<=0.6, Na<=0) [RHS<=3]` | #3100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3083 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #3044, #3046, #3047, #3106, #3168, #3199, #3205 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3143 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3) [RHS<=3]` | #3045, #3170 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3154 `Ca <- (Ba<=0, K<=0.4, Mg<=0.6, Si<=0.1) [RHS<=3]` | #3048, #3050 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3057 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #3142 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3059 `Ca <- (Al<=0.6, Mg<=0.2, Si<=0) [RHS<=3]` | #3138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3191 `Ca <- (Al<=0.2, K<=0.1, Si<=0.4, Type<=0) [RHS<=3]` | #3066, #3124, #3188, #3189 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3141 `Ca <- (Al<=0.4, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3067 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3109 `Ca <- (K<=0, Mg<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #3069 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3075 `Ca <- (K<=0.6, Mg<=0.2, Na<=0.6, Type<=2) [RHS<=3]` | #3078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3183 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3076, #3082, #3114, #3117, #3181, #3185 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3079 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #3213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3084 `Ca <- (K<=0.6, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #3110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3085 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.4, Si<=0.6) [RHS<=3]` | #3206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3171 `Ca <- (Ba<=1, Mg<=0.6, Si<=0.6, Type<=2) [RHS<=3]` | #3107, #3169 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3180 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3111, #3112 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3118 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #3157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3214 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #3127 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3133 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=3]` | #3134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3139 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=3]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3176 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0.1, Si<=0.6) [RHS<=3]` | #3148, #3151 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3201 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=3]` | #3202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3209 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #3211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3215 `Ca <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=2]` | #3307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3216 `Ca <- (Al<=0, ID<=4, Na<=0.6) [RHS<=2]` | #3229, #3398, #3478, #3479, #3616 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #3217 `Ca <- (Al<=0, ID<=6, Na<=0.1) [RHS<=2]` | #3303, #3423, #3475, #3514, #3515, #3592, #3595 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #3220 `Ca <- (Al<=0.1, ID<=2, Na<=0.6) [RHS<=2]` | #3480 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3222 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3330, #3379, #3495, #3532 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3420 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3223 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3224 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3376 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3382 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3225, #3334 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3227, #3329, #3360, #3365, #3375, #3378, #3383, #3498, #3564, #3570, #3571 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #3231 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #3582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3232 `Ca <- (Ba<=1, ID<=6, Mg<=0, Si<=0.3) [RHS<=2]` | #3255, #3369, #3559 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3505 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #3236, #3356, #3463, #3540 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3354 `Ca <- (Fe<=0, ID<=6, K<=0.6, Na<=0.5, Si<=0.2) [RHS<=2]` | #3237, #3318 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3620 `Ca <- (Ba<=0, ID<=6, Na<=0.4, Si<=0.2) [RHS<=2]` | #3238 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3536 `Ca <- (ID<=1, K<=0.6, Na<=0.2) [RHS<=2]` | #3241 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3242 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #3284, #3450, #3456, #3457, #3483 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3244 `Ca <- (Al<=0, K<=0.6, Na<=0.2, Type<=0) [RHS<=2]` | #3245, #3388 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3250 `Ca <- (Al<=0.1, K<=0.1, Na<=0, Type<=2) [RHS<=2]` | #3279 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3251 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #3345 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3445 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3257 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3417 `Ca <- (Al<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3258, #3350, #3444, #3509, #3561, #3576, #3608 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #3342 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #3259, #3267, #3282, #3313, #3609 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3261 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.6, Type<=3) [RHS<=2]` | #3273, #3551 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3310 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #3263, #3322 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3264 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #3274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3600 `Ca <- (Ba<=1, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3265, #3325, #3427, #3575 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3341 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #3268, #3316, #3343, #3412, #3464, #3512 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 2 | #3543 `Ca <- (ID<=6, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #3270, #3372, #3392, #3545 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3618 `Ca <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #3272, #3393, #3548 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3414 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]` | #3275, #3306, #3441 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3283 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #3286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3534 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.5, Si<=0) [RHS<=2]` | #3287, #3510 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3288 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #3293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3460 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #3289 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3421 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #3291, #3366, #3499 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3294 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #3529 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3538 `Ca <- (ID<=1, K<=0.3, Na<=0.6) [RHS<=2]` | #3295, #3301, #3368, #3405, #3520, #3522, #3586, #3589 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3296 `Ca <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.6) [RHS<=2]` | #3430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3297 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2) [RHS<=2]` | #3476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3583 `Ca <- (Al<=0.5, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3299 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3305 `Ca <- (Al<=0.6, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #3300 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3521 `Ca <- (Al<=0.1, ID<=3, Si<=0.6) [RHS<=2]` | #3302, #3401, #3593 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3304 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #3323, #3500, #3544, #3594 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3610 `Ca <- (Al<=0.6, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #3312 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3607 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #3315, #3605 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3319 `Ca <- (Ba<=1, Fe<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3321 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=0.6, Si<=0.6) [RHS<=2]` | #3449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3563 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=2]` | #3326, #3524, #3530, #3569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3374 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3327, #3328 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3380 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=2]` | #3331 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3385 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.6) [RHS<=2]` | #3332, #3335, #3496, #3533 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3333 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.6, Type<=4) [RHS<=2]` | #3431 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3340 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #3344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3346 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3628 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3348 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #3435, #3553 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3349 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3557 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3362 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3492 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3384 `Ca <- (Al<=0.6, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3363, #3491, #3493 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3364 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3501 `Ca <- (ID<=6, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #3370, #3581, #3590, #3596 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3371 `Ca <- (Ba<=0, ID<=6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #3461 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3377 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3381, #3494, #3497, #3531 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3386 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #3580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3387 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #3470 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3394 `Ca <- (Al<=0.6, ID<=6, Na<=0.1, Si<=0.3) [RHS<=2]` | #3619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3516 `Ca <- (Al<=0.6, ID<=2, Si<=0.2) [RHS<=2]` | #3396, #3542 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3539 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #3403, #3550, #3622 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3406 `Ca <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=2]` | #3624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3407 `Ca <- (Al<=0.6, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #3623 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3409 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #3437 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3411 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #3535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3413 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #3458, #3468, #3579, #3613, #3614 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 2 | #3418 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3454 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0) [RHS<=2]` | #3424, #3601 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3433 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #3442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3438 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #3556 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3439 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.6) [RHS<=2]` | #3440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3448 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #3617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3469 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #3486, #3487 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3627 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | #3471, #3473, #3626 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3472 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.6, Si<=0.6, Type<=3) [RHS<=2]` | #3474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3477 `Ca <- (Al<=0.4, ID<=6, K<=0.1, Na<=0.6) [RHS<=2]` | #3541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3502 `Ca <- (ID<=3, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #3599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3507 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3511, #3555, #3625 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3577 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3508, #3629 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3526 `Ca <- (K<=0.6, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #3527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3528 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3565 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #3612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3568 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.6, Type<=0) [RHS<=2]` | #3578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3584 `Ca <- (Al<=0.2, ID<=6, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3585 `Ca <- (Al<=0.1, ID<=6, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4200 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #3633, #3743 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3654 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1]` | #3634, #3694, #3744, #3797, #4123, #4125, #4201 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3635 `Ca <- (Al<=0.4, ID<=5, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=1]` | #3640, #3703 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3648 `Ca <- (Al<=0.5, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #3636, #3637, #3647, #3704, #3707, #3793, #3974 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3798 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3638, #3705, #3792, #3802, #3970, #4162 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3796 `Ca <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3639, #4212 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3641 `Ca <- (Al<=0.6, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #3790, #3967 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3642 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #3643, #3706 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3831 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Mg<=0.6, Si<=0.6) [RHS<=1]` | #3644, #3662 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4204 `Ca <- (Al<=0.3, ID<=6, K<=0.1, Si<=0.1) [RHS<=1]` | #3645, #3665, #3825, #3826, #3955, #3969 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #3646 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=1]` | #3981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3650 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #3935, #4046, #4179, #4270 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3655 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #3716, #3830, #4261 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3656 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #3658, #3668, #3966, #3982, #4059, #4077, #4114 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3971 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3661, #3676, #3679, #3682, #3788, #3794, #4073, #4193 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #3973 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=1]` | #3663, #3815 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3664 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=1]` | #3678, #4075, #4080 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3980 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.6, Si<=0.3) [RHS<=1]` | #3666, #3684, #3789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3964 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #3667, #3680, #3683, #3978 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3669 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Mg<=0.6, Si<=0.4) [RHS<=1]` | #3677 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4124 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.6) [RHS<=1]` | #3670, #3693, #3976, #4076, #4127, #4195 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4027 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.6) [RHS<=1]` | #3671, #3807, #4138, #4141 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #3673 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=0.6, Type<=0) [RHS<=1]` | #3672, #4137 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4024 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3674, #4031 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4079 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #3681, #3979, #4081, #4116, #4142 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3770 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #3686 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3759 `Ca <- (Ba<=0, K<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #3687 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4082 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #3688, #3782, #3809 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3709 `Ca <- (Al<=0, K<=0, Na<=0.3, Type<=0) [RHS<=1]` | #3690, #3768, #3775, #3988 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3996 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #3691, #3730, #3997 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4126 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #3692, #3741, #3993, #4207 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3695 `Ca <- (Ba<=1, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=1]` | #3799, #4164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3696 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #4023 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4010 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #3698, #3747 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4026 `Ca <- (ID<=3, K<=0.6, Mg<=0.4, Na<=0.1) [RHS<=1]` | #3699, #3732 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3954 `Ca <- (ID<=6, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=1]` | #3700, #3806, #3817, #3819, #3949 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3715 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #3828, #4181 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4001 `Ca <- (Al<=0, ID<=4, Na<=0.5, Si<=0.6) [RHS<=1]` | #3719, #3746, #3921, #4002, #4038, #4268 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4037 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3722, #3851, #3858 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3723 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3724 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3725 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #3854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3941 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.6, Si<=0) [RHS<=1]` | #3726, #3727, #3850, #3870, #3883, #4133, #4243, #4259 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4035 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3728, #4269 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4003 `Ca <- (Al<=0.6, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #3731, #4168, #4170, #4262 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4007 `Ca <- (Al<=0.2, ID<=6, Na<=0.2, Si<=0.1) [RHS<=1]` | #3733 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3734 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.6) [RHS<=1]` | #3962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4205 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #3735, #3738, #4210 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3736 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=1]` | #3748, #3975 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3737 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #4140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4019 `Ca <- (ID<=6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3739, #3820, #4206 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3740 `Ca <- (Al<=0.3, ID<=6, K<=0, Na<=0.2, Si<=0.6) [RHS<=1]` | #3829, #4217 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4196 `Ca <- (Al<=0.1, ID<=3, K<=0.6, Si<=0.6) [RHS<=1]` | #3742, #4121 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4020 `Ca <- (ID<=1, K<=0.6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3749, #3833, #3960, #4118, #4167, #4202, #4213, #4214 | sbilanciata × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3752 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #3874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3753 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #3899, #4128, #4266, #4267 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #3754 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #3876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3755 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #3878, #3906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3760 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #4223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3985 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #3761, #3834, #3844, #4068, #4229, #4236 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #4086 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #3776 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4087 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #3777, #3934 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4040 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Si<=0) [RHS<=1]` | #3780 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4090 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #3781, #4156 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3927 `Ca <- (Al<=0, Na<=0.2, Si<=0.2, Type<=1) [RHS<=1]` | #3785, #3990 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3928 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #3786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3968 `Ca <- (Ba<=1, ID<=6, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #3791, #3805, #3959 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3800 `Ca <- (Al<=0.6, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #4008, #4166, #4265 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3801 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #4028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3803 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #3965 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4117 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #3808, #4198 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3957 `Ca <- (ID<=6, K<=0.6, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #3810, #3812, #3822, #3956 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3951 `Ca <- (ID<=6, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3811, #3953 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4134 `Ca <- (Al<=0.2, ID<=6, K<=0.6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3813 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4029 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3814, #3821, #3823, #3958 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #4030 `Ca <- (ID<=2, K<=0.3, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3816, #3952, #4022, #4119, #4163, #4209 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3818 `Ca <- (Al<=0.3, ID<=6, K<=0.6, Mg<=0.6, Si<=0.3) [RHS<=1]` | #3824, #3827 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3835 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #4105 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3942 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3836, #3938, #4047, #4178, #4272 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3936 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3837 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3838 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=1]` | #3891 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3840 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3884, #3889 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3841 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.3) [RHS<=1]` | #3885, #4107 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3843 `Ca <- (Al<=0.1, K<=0.6, Mg<=0.6, Na<=0.5, Si<=0.5) [RHS<=1]` | #3882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3862 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #3845, #4053 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3864 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #3847, #4062 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3860 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #3849, #4057 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3852 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #3893, #3895 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3853 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #4058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4041 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #3856, #3861 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3857 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.3, Si<=0.2) [RHS<=1]` | #4055, #4172 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3859 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #4061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3863 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.5) [RHS<=1]` | #4063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3866 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3869 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.1) [RHS<=1]` | #4067, #4069, #4070, #4176, #4177 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4258 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #3873, #4051 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4246 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #3877 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4254 `Ca <- (Al<=0.6, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #3879, #3918, #4255 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3888 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3886, #3894 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4154 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3898, #3913, #3914, #3917 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3911 `Ca <- (K<=0.2, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3900, #4131, #4275, #4276, #4277 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #4148 `Ca <- (K<=0.1, Mg<=0.6, Na<=0, Type<=0) [RHS<=1]` | #3904 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3907 `Ca <- (K<=0, Mg<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #3908, #4147, #4183, #4279 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3912 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4278 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #3915, #4132, #4174 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4039 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.6) [RHS<=1]` | #3919, #4150, #4234, #4241 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3922 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=1]` | #3920, #4130, #4151, #4271 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #3925 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #4089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3939 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #4043, #4189, #4251, #4253, #4273 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4260 `Ca <- (Fe<=0, ID<=1, K<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #3943, #3946 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4025 `Ca <- (ID<=6, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #3950 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4144 `Ca <- (Al<=0.6, ID<=1, Si<=0.2) [RHS<=1]` | #3972, #4192 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3987 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #3992 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4208 `Ca <- (Al<=0, ID<=5, K<=0.6, Si<=0.2) [RHS<=1]` | #3994, #4074, #4135 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4021 `Ca <- (ID<=2, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=1]` | #4194 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4240 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #4044 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4056 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.2) [RHS<=1]` | #4173 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4103 `Ca <- (Al<=0.3, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=1]` | #4106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4149 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #4153 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4219 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #4184 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4221 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #4185, #4220 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4199 `Ca <- (Al<=0.3, ID<=6, K<=0, Si<=0.3) [RHS<=1]` | #4211 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4222 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4226 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #4237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4232 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #4235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4429 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #4283, #4286, #4376, #4617 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #4367 `Ca <- (Al<=0, Ba<=0, ID<=2, Si<=0.3) [RHS<=0]` | #4285, #4300, #4301, #4321, #4322, #4329, #4342, #4344, #4377, #4386, #4442, #4458, #4462, #4497, #4630, #4658, #4664 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #4288 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #4316, #4326, #4478 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4290 `Ca <- (Al<=0.3, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #4297, #4312, #4604, #4626, #4640, #4644 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 0 | #4307 `Ca <- (Al<=0.6, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #4643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4309 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0]` | #4317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4311 `Ca <- (Al<=0.1, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #4361, #4401, #4460 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4637 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #4323, #4324, #4330 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #4333 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #4366, #4370, #4373, #4374, #4379, #4396, #4405, #4422, #4423, #4427, #4439, #4466, #4467, #4468, #4475, #4476, #4527, #4530, #4582, #4627, #4668, #4669 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #4336 `Ca <- (ID<=1, K<=0.6, Mg<=0.1, Na<=0.1) [RHS<=0]` | #4349, #4403, #4404, #4490 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4365 `Ca <- (Ba<=0, ID<=2, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #4380, #4395, #4412, #4414 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #4375 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #4383, #4424 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4382 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #4492 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4415 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #4629 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4430 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #4434, #4435, #4444, #4459, #4489, #4509, #4657, #4663 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #4440 `Ca <- (Al<=0.4, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #4567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4529 `Ca <- (ID<=2, K<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #4443, #4602 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4473 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #4445, #4474, #4481, #4522, #4585, #4670 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4477 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #4446 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4448 `Ca <- (Al<=0.4, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.6) [RHS<=0]` | #4449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4452 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #4453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4482 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.6) [RHS<=0]` | #4583 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4484 `Ca <- (Al<=0.2, ID<=2, K<=0.5, Mg<=0.1, Si<=0.2) [RHS<=0]` | #4608, #4610 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4558 `Ca <- (Al<=0.2, K<=0, Mg<=0.2, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0]` | #4564 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4603 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #4575, #4618 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 3 | #4678 `Ba <- (Fe<=6) [RHS<=3]` | #4674, #4676, #4677, #4680 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #4790 `Ba <- (ID<=6, Na<=0.6, Si<=0.6) [RHS<=2]` | #4681, #4726, #4765 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4682 `Ba <- (Ca<=0, Si<=0.6) [RHS<=2]` | #4725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4787 `Ba <- (K<=0.6, Na<=0.6, Si<=0.5) [RHS<=2]` | #4684, #4698, #4758, #4808 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4814 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #4686 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4687 `Ba <- (Al<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #4716, #4750 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4813 `Ba <- (Al<=0.2, Na<=0) [RHS<=2]` | #4688, #4803, #4821 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4702 `Ba <- (Ca<=4, Mg<=0.6, Na<=0.1) [RHS<=2]` | #4690, #4745 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4691, #4694, #4743 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4817 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #4692, #4782 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4693 `Ba <- (Al<=0.6, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #4767 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4755 `Ba <- (Al<=0.2, Ca<=1, Si<=0.6, Type<=4) [RHS<=2]` | #4695, #4742, #4748, #4780, #4792 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4700 `Ba <- (ID<=4, Na<=0.4) [RHS<=2]` | #4819 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4724 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #4703, #4718, #4733 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735, #4805 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4705, #4734, #4781, #4809 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4732 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.6) [RHS<=2]` | #4707, #4738, #4760, #4764, #4766 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4710 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #4769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4711 `Ba <- (K<=0.4, Si<=0.6, Type<=4) [RHS<=2]` | #4807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4822 `Ba <- (Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #4712, #4779 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4714 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #4727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4715 `Ba <- (Al<=0, Si<=0.6, Type<=1) [RHS<=2]` | #4728, #4751 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4788 `Ba <- (K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4717, #4736, #4754, #4783, #4793 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4722 `Ba <- (Na<=0.4, Si<=0) [RHS<=2]` | #4756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4729 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #4784 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4737 `Ba <- (Ca<=2, K<=0.6, Si<=0.6, Type<=4) [RHS<=2]` | #4811 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4739 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.6) [RHS<=2]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4800 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #4740, #4744, #4776, #4777, #4778 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #4741 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #4763, #4791 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4747 `Ba <- (Al<=0.4, Ca<=2, Na<=0.6, Si<=0.5) [RHS<=2]` | #4789, #4812 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4802 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #4749, #4753, #4757 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4796 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #4759, #4761, #4772, #4773, #4774, #4799 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4785 `Ba <- (Ca<=1, K<=0.2, Na<=0.6) [RHS<=2]` | #4771, #4786, #4806 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4815 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #4775, #4795, #4798 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4801 `Ba <- (Ca<=4, Na<=0.1, Si<=0.4) [RHS<=2]` | #4820 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4824 `Ba <- (Al<=0.6, ID<=6, Na<=0) [RHS<=1]` | #5081 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4826 `Ba <- (Al<=0.1, ID<=3, Na<=0.6) [RHS<=1]` | #4941, #5078 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4829 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4889, #5089 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4831 `Ba <- (Ca<=0, Mg<=0.6, Si<=0.6) [RHS<=1]` | #4852, #4860, #4871, #4896, #4915, #4944, #4951, #4962, #4966, #5007, #5035, #5037, #5040, #5042 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #4908 `Ba <- (Ca<=1, K<=0.3, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4832, #4900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4833 `Ba <- (Ca<=1, ID<=6, K<=0.6, Na<=0.4) [RHS<=1]` | #4842, #4922 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4834 `Ba <- (Al<=0.6, Na<=0.4, Si<=0) [RHS<=1]` | #4837, #5020, #5029, #5047 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4838 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #4859, #4876, #5014 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4841 `Ba <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=1]` | #4869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4937 `Ba <- (ID<=6, K<=0.6, Na<=0.2) [RHS<=1]` | #4843 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4844 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #5024 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4846 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #5015, #5021, #5045, #5048 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #5022, #5067 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4848 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #4935, #5003, #5071 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4850 `Ba <- (ID<=6, K<=0.4, Si<=0.6) [RHS<=1]` | #4864, #4938, #4979, #4981, #5046, #5087 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4913 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4879 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4874 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #4854, #4855 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4856 `Ba <- (Al<=0.6, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4894, #4948, #4983, #5055 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4892 `Ba <- (Ca<=2, K<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #4857, #4947, #4972, #4974, #5034 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4858 `Ba <- (Al<=0, K<=0.6, Na<=0.6, Si<=0.5) [RHS<=1]` | #4961, #5025, #5044, #5049 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 1 | #4861 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #4945, #5059 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #4863, #4970, #4990, #5073, #5088 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #4912 `Ba <- (K<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4865, #4969, #4996, #4998 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4866 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4, Type<=2) [RHS<=1]` | #4906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4867 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #4899 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | #4898, #5051 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4870 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #4982 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4873 `Ba <- (ID<=5, K<=0) [RHS<=1]` | #4927, #5064 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4875 `Ba <- (Al<=0.6, Na<=0, Type<=0) [RHS<=1]` | #4949 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4878 `Ba <- (Al<=0.6, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5056 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #4884, #4897, #4973 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #5043 `Ba <- (Al<=0.6, Ca<=1, Mg<=0.6, Si<=0.6) [RHS<=1]` | #4886, #4994 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4887, #4957 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4903 `Ba <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=1]` | #4888, #4919, #4920, #4977, #5019, #5080 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4893, #4958, #4960, #4963 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #4901 `Ba <- (Al<=0.6, ID<=6, Si<=0.3) [RHS<=1]` | #4978, #5018 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #4918, #5017, #5031, #5079, #5082 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4926 `Ba <- (Ca<=3, ID<=6, K<=0.1) [RHS<=1]` | #4905, #5065 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4909 `Ba <- (Al<=0, Ca<=1, Mg<=0.6) [RHS<=1]` | #4943, #5005 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4910 `Ba <- (Al<=0.1, Ca<=0, Mg<=0.6) [RHS<=1]` | #4924, #4931, #4950, #4953, #4964, #5006, #5028, #5036, #5039, #5041, #5060, #5061 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #4921 `Ba <- (Al<=0.6, ID<=4, Mg<=0.6, Na<=0.5) [RHS<=1]` | #5074, #5075, #5076 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4997 `Ba <- (Al<=0.4, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=1]` | #4923 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5070 `Ba <- (Al<=0.6, K<=0.3, Si<=0.1, Type<=1) [RHS<=1]` | #4925, #5072 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4928 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #5038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5085 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #4939, #4942, #5077 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #5083 `Ba <- (Ca<=2, ID<=3, Na<=0.5) [RHS<=1]` | #4940, #5084 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #4946, #5008, #5009 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4956 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #5062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4959 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #4971, #5032, #5033 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #5011 `Ba <- (Al<=0.6, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4967, #4968, #5000 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4987 `Ba <- (Al<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #5004 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4988 `Ba <- (K<=0.6, Mg<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #5001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4991 `Ba <- (K<=0.6, Mg<=0.6, Si<=0, Type<=1) [RHS<=1]` | #5002, #5016 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4992 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #4995 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4999 `Ba <- (Al<=0.4, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #5012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5013 `Ba <- (Al<=0.3, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5027 `Ba <- (Al<=0.1, ID<=6, Mg<=0.6) [RHS<=1]` | #5063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5090 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #5092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5252 `Ba <- (Al<=0.3, ID<=6, Na<=0.3, Si<=0.1) [RHS<=0]` | #5094, #5135, #5146, #5167, #5169, #5207, #5209, #5248 | condizione ridondante × 8 |
| RHS=Ba, soglia 0 | #5099 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #5113, #5163, #5202, #5222, #5230 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #5102 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #5217 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5104 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #5129, #5184, #5185 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5172 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #5105, #5177, #5215, #5262 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5106 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #5158 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5107 `Ba <- (Al<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0]` | #5130, #5199, #5267 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5108 `Ba <- (Al<=0.1, K<=0.3, Na<=0.6, Si<=0.1) [RHS<=0]` | #5200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5109 `Ba <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.2) [RHS<=0]` | #5114, #5123, #5152, #5155, #5201 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #5204 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.6, Na<=0) [RHS<=0]` | #5110, #5206, #5227, #5228, #5246, #5247 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5116 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #5157, #5183, #5197 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #5124 `Ba <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.1) [RHS<=0]` | #5213, #5249 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5216 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.6) [RHS<=0]` | #5136, #5148 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #5259 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #5137, #5168, #5260 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5138 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #5218, #5258, #5271 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #5141 `Ba <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0]` | #5142, #5156, #5182, #5272 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #5212 `Ba <- (Al<=0.6, ID<=1, Mg<=0.2, Si<=0.1) [RHS<=0]` | #5144, #5145, #5147, #5208 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #5186 `Ba <- (Al<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0]` | #5189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5261 `Ba <- (Al<=0.1, ID<=6, Na<=0.5, Si<=0.1) [RHS<=0]` | #5269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5281 `Fe <- (RI<=0.6) [RHS<=1]` | #5278, #5280, #5282, #5284 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5286 `Fe <- (Al<=0.5, ID<=4, Na<=0.6) [RHS<=0]` | #5289, #5432 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5431 `Fe <- (Ca<=2, ID<=5, Na<=0.3) [RHS<=0]` | #5288, #5359 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5292 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #5291, #5386 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5293 `Fe <- (Al<=0.4, Na<=0.6, Si<=0.4) [RHS<=0]` | #5337 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5349 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #5296, #5307, #5312, #5381 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #5297 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #5437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5298 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #5308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5314 `Fe <- (Al<=0.3, Si<=0.4, Type<=2) [RHS<=0]` | #5299, #5330 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5301 `Fe <- (Mg<=0.6, Na<=0) [RHS<=0]` | #5342 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5338 `Fe <- (Al<=0.6, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5302, #5332 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5396 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #5303, #5316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5333 `Fe <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=0]` | #5304, #5365 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5306 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5415 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #5311, #5344, #5362, #5366, #5370, #5388, #5424 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5329 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #5313, #5336, #5361 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #5331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5317 `Fe <- (Al<=0.5, Si<=0.1, Type<=2) [RHS<=0]` | #5395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5319 `Fe <- (ID<=6, K<=0.1) [RHS<=0]` | #5321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5322 `Fe <- (K<=0.1, Si<=0.6, Type<=2) [RHS<=0]` | #5405, #5423 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5323 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #5404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5325 `Fe <- (Na<=0.4, Si<=0.1) [RHS<=0]` | #5401 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5327 `Fe <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5334 `Fe <- (Al<=0.5, ID<=6, Si<=0.1) [RHS<=0]` | #5346, #5380 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5341, #5348, #5392 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5373 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #5343, #5382 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5347 `Fe <- (ID<=6, Mg<=0.5, Si<=0.6) [RHS<=0]` | #5360, #5383 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5351 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #5406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5352 `Fe <- (Al<=0.5, ID<=4, Type<=0) [RHS<=0]` | #5421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5353, #5422 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5403 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #5355 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5364 `Fe <- (Al<=0.5, Ca<=1, K<=0.6, Si<=0.4) [RHS<=0]` | #5368, #5385, #5391 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #5390 `Fe <- (Mg<=0.6, Na<=0.6, Si<=0.4) [RHS<=0]` | #5369 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5433 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #5371 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5374 `Fe <- (Ca<=1, ID<=5, K<=0.6) [RHS<=0]` | #5375, #5378, #5379 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #5407 `Fe <- (Al<=0.5, ID<=6, Na<=0.6, Si<=0.6) [RHS<=0]` | #5376, #5377 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5393 `Fe <- (Al<=0.5, ID<=6, Mg<=0.5) [RHS<=0]` | #5394 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #5417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5409 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #5411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5446 `Type <- (Fe<=6) [RHS<=6]` | #5442, #5444, #5445, #5447 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #5448 `Type <- (Al<=0.6, Na<=0, Si<=0.3) [RHS<=5]` | #5450, #5455, #5458, #5461 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #5451 `Type <- (K<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #5449, #5459 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #5456 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #5457 `Type <- (Ba<=0, Na<=0.1, Si<=0.2) [RHS<=5]` | #5462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #5488 `Type <- (Al<=0.6, Mg<=0, Na<=0) [RHS<=2]` | #5518 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5582 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #5553, #5556, #5568, #5571, #5585, #5595 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #5554 `Type <- (Al<=0.2, ID<=6, Na<=0.6) [RHS<=1]` | #5587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5555 `Type <- (Al<=0.6, ID<=6, Na<=0.5) [RHS<=1]` | #5596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5558 `Type <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5565, #5591 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5559 `Type <- (ID<=6, K<=0.6, Na<=0.5) [RHS<=1]` | #5566, #5592 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #5586 `Type <- (Al<=0.6, ID<=6, Si<=0.4) [RHS<=1]` | #5560, #5570, #5594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5577 `Type <- (ID<=2, K<=0.3) [RHS<=1]` | #5561, #5581 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5579 `Type <- (ID<=1, K<=0.6) [RHS<=1]` | #5562, #5573 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #5599 `Type <- (ID<=1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5603, #5616, #5633, #5681, #5747 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5748 `Type <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=0]` | #5600, #5604, #5617 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5720 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #5601, #5655, #5677, #5741, #5761 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 0 | #5621 `Type <- (ID<=2, K<=0.6, Na<=0.2) [RHS<=0]` | #5602, #5634, #5751 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5749 `Type <- (Ca<=1, ID<=3, Na<=0.2) [RHS<=0]` | #5606, #5619, #5678 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5672 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #5607, #5620, #5679, #5750 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #5728 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #5611, #5673, #5674, #5702 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #5637 `Type <- (ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0]` | #5613, #5628, #5629, #5642, #5651, #5652, #5659, #5690, #5724, #5736, #5742, #5754 | sbilanciata × 8; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5618 `Type <- (ID<=2, K<=0, Na<=0.6) [RHS<=0]` | #5643, #5726, #5739 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5644 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #5623, #5697, #5703, #5721, #5732 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #5627 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5636, #5650, #5758 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5630 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #5638, #5653, #5759 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5647 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.6) [RHS<=0]` | #5649, #5722, #5723, #5733, #5734 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=Type, soglia 0 | #5725 `Type <- (Ca<=1, ID<=6, K<=0, Mg<=0) [RHS<=0]` | #5654, #5692, #5740 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5657 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #5662 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5738 `Type <- (Al<=0.2, ID<=6, K<=0, Mg<=0.2) [RHS<=0]` | #5712 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5756 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #5757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5276 | `Fe <- (Al<=0.6) [RHS<=1]` | 1478 |
| 5282 | `Fe <- (Ba<=6) [RHS<=1]` | 2522 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 63.14%; il minimo è 63.14%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 3079 regole riduce il termine quadratico di circa **3.5 volte** ((5763/3079)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1643 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_4/soglia_6/rfd_potate_glass_107_4_soglia_6.csv`
