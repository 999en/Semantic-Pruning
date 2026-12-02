# Potatura semantica delle RFD — glass_86_5, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_86_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1002 |
| RFD rimosse | 509 |
| Riduzione | 33.7% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1002 |
| Cluster con più di una RFD | 175 |
| Cluster da una sola RFD | 827 |
| RFD con donor set vuoto (non fuse) | 520 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.27x |

## Lettura del risultato

La riduzione è 33.7% (509 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 175 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Type, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #1456 `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1456 | `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]` | 3 | 10 | 0.2857 | 0.0000 | **rappresentante** |
| 1490 | `Type <- (Al<=0.3, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | 4 | 10 | 0.2857 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 1505 | `Type <- (ID<=3, Na<=0.2, Si<=0.3) [RHS<=0]` | 3 | 7 | 0.4107 | 0.1429 | sbilanciata (somma distanze 0.4107 contro 0.2857) |

La regola #1490 ha 4 attributi LHS contro 3 di #1456, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Type, soglia RHS=0. Cluster di 5 regole; rappresentante scelta: #1461 `Type <- (ID<=2, K<=0.3, Na<=0.3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1457 | `Type <- (ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0]` | 3 | 11 | 0.3818 | 0.1000 | sbilanciata (somma distanze 0.3818 contro 0.2000) |
| 1459 | `Type <- (ID<=2, Mg<=0.3, Na<=0.2) [RHS<=0]` | 3 | 10 | 0.4727 | 0.1000 | sbilanciata (somma distanze 0.4727 contro 0.2000) |
| 1461 | `Type <- (ID<=2, K<=0.3, Na<=0.3) [RHS<=0]` | 3 | 10 | 0.2000 | 0.0000 | **rappresentante** |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #1461 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #1459 (0.4727). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.3 | #42 `Mg <- (ID<=1, Na<=0) [RHS<=0.3]` | #27, #39, #58, #65, #70 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.3 | #31 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #67 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #35 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #56, #68 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #38 `Mg <- (ID<=2, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #69 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #85 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #80, #86, #100 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #88 `Mg <- (Ba<=0, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.2]` | #90, #94, #98 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.2 | #96 `Mg <- (ID<=1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #99 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #101 `Mg <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #102, #114, #119, #120, #123, #124, #127, #128 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #145 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #154, #161 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.3 | #233 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #234, #237, #238, #242, #243, #244, #245, #246 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #248 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #250 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #255 `K <- (Al<=0, Na<=0, Si<=0.2) [RHS<=0.3]` | #253, #254, #258, #259, #260, #262, #266, #268, #270, #271, #272, #274, #275, #277, #279, #281, #286, #289, #292, #295, #299 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #303 `K <- (Ca<=0, ID<=1, Na<=0.1) [RHS<=0.3]` | #256, #264, #283 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #257 `K <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.1) [RHS<=0.3]` | #263, #302 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #265 `K <- (Ca<=0, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #261, #267, #269, #273, #276, #278, #280, #284, #288, #291, #293, #297, #304 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.3 | #282 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #287, #290, #294, #298 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #300 `K <- (Ba<=1, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #307 `K <- (Al<=0.1, ID<=3, Na<=0) [RHS<=0.2]` | #305, #308, #309, #310, #311, #312, #313, #315, #316, #317, #318, #319, #320, #321, #322, #323, #324, #325, #326, #327, #328, #329, #330, #331, #332, #333, #335, #336, #337, #338, #340, #341, #342, #343, #344, #345, #346, #347, #348, #349, #350, #351, #352, #353, #354, #355, #356, #357, #358, #359, #360, #361, #362, #363, #364, #365, #366, #367, #369, #370, #371, #373, #376, #377, #379, #382, #384 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.2 | #314 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #334, #339, #383 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #381 `K <- (Ca<=0, ID<=3, Na<=0) [RHS<=0.2]` | #368, #374 | condizione ridondante × 2 |
| RHS=K, soglia 0.2 | #372 `K <- (Ba<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #375, #378, #380, #385 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.1 | #386 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #388, #389, #390, #391, #395, #396, #397, #398, #399, #400, #401, #402, #403, #404, #405, #406, #407, #408, #409, #410, #411, #413, #414, #415, #416, #417, #418, #419, #420, #421, #422, #423, #424, #425, #426, #427, #428, #429, #430, #431, #432, #433, #434, #435, #436, #437, #438, #439, #440, #441, #442, #443, #444, #445, #446, #447, #449, #451 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.1 | #392 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #412, #448 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #393 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0) [RHS<=0.1]` | #394, #450, #452 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0 | #453 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #455, #456, #457, #458, #459, #461, #462, #464, #465, #466, #467, #468, #470, #472, #473, #474, #475, #477, #478, #479, #482, #485, #486, #487, #488, #489, #490, #491, #492, #493, #495 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0 | #454 `K <- (Al<=0.3, ID<=1, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=0]` | #476, #480 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #469 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0) [RHS<=0]` | #460, #463, #471, #481, #483, #484, #494, #497, #498 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #505 `Ca <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=3]` | #530, #541, #573 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #506 `Ca <- (Mg<=0.3, Si<=0, Type<=2) [RHS<=3]` | #534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #526 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #508, #580 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #539 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.2, Type<=3) [RHS<=3]` | #509, #577 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #510 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #513 `Ca <- (K<=0.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #565 `Ca <- (Mg<=0.2, Na<=0.3, Si<=0) [RHS<=3]` | #514, #571, #576 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #591 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #516 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #569 `Ca <- (K<=0.1, Na<=0.2, Si<=0.3) [RHS<=3]` | #517, #585 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #518 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.3) [RHS<=3]` | #519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #520 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #546 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #528 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #538 `Ca <- (K<=0.2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=3]` | #537, #578 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #543 `Ca <- (K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=3]` | #542, #584 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #550 `Ca <- (Mg<=0.2, Na<=0.1, Type<=3) [RHS<=3]` | #552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #555 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=2) [RHS<=3]` | #557, #579 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #587 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.3, Type<=1) [RHS<=3]` | #588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #592 `Ca <- (Al<=0.3, ID<=1, Na<=0.2) [RHS<=2]` | #663, #669 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #705 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #601 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #602 `Ca <- (ID<=3, K<=0.3, Si<=0) [RHS<=2]` | #646, #653 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #605 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.2) [RHS<=2]` | #686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #606 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=2]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #668 `Ca <- (Al<=0.3, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #608, #702 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #610 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #626, #629 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #611 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.3) [RHS<=2]` | #625 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #612 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.3) [RHS<=2]` | #618, #627, #628, #675 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #615 `Ca <- (Al<=0.3, K<=0.1, Na<=0.2, Si<=0) [RHS<=2]` | #718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #616 `Ca <- (K<=0.3, Na<=0.3, Si<=0, Type<=1) [RHS<=2]` | #695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #619 `Ca <- (K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #681 `Ca <- (Al<=0.3, K<=0, Na<=0) [RHS<=2]` | #624 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #698 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #630, #632 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #642 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #640 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #645 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #693 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #719 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Si<=0.3, Type<=3) [RHS<=2]` | #647, #649 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #714 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #650, #659 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #651 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.1, Type<=3) [RHS<=2]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #674 `Ca <- (Al<=0.3, Na<=0.3, Si<=0, Type<=2) [RHS<=2]` | #657, #713 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #661 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #664 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=2]` | #717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #671 `Ca <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #670, #707 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #672 `Ca <- (ID<=3, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=2]` | #706, #711 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #673 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=2]` | #703 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #690 `Ca <- (Ba<=0, K<=0.3, Mg<=0.3, Si<=0) [RHS<=2]` | #704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #721 `Ca <- (Al<=0.1, ID<=3, Na<=0) [RHS<=1]` | #722, #730, #774, #819 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #851 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #723, #877 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #727 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #733 `Ca <- (ID<=3, K<=0.1, Si<=0) [RHS<=1]` | #728, #777, #792, #829, #845 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #729 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.3, Si<=0.3) [RHS<=1]` | #813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #734 `Ca <- (ID<=3, K<=0.3, Mg<=0.3, Na<=0.3) [RHS<=1]` | #807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #818 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #736, #737, #823 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #739 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.1) [RHS<=1]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #740 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #778 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #742 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.3) [RHS<=1]` | #779 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #743 `Ca <- (Al<=0.3, Ba<=1, Mg<=0.2, Si<=0) [RHS<=1]` | #787, #840 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #791 `Ca <- (Al<=0.3, ID<=1, Si<=0.2) [RHS<=1]` | #744 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #749 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #795, #796 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #750 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #797 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #806 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #752, #754, #767, #799, #831, #839, #844 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #753 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.2) [RHS<=1]` | #764, #768, #803, #835 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #786 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #757 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #772 `Ca <- (Al<=0.1, K<=0.3, Na<=0, Type<=0) [RHS<=1]` | #781, #870 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #782 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.3) [RHS<=1]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #783 `Ca <- (Al<=0.3, Ba<=0, ID<=1, Si<=0.3) [RHS<=1]` | #850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #784 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #785 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #887 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #794 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.3, Type<=2) [RHS<=1]` | #801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #836 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #798 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #811 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0) [RHS<=1]` | #863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #814 `Ca <- (ID<=3, K<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #820 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #821 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #825 `Ca <- (ID<=1, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=1]` | #869 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #853 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Si<=0.3) [RHS<=1]` | #854 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #882 `Ca <- (Al<=0.2, ID<=3, Na<=0.2, Si<=0.3) [RHS<=1]` | #860 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #889 `Ca <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.1, Si<=0.1) [RHS<=0]` | #1029 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #988 `Ca <- (Al<=0.2, ID<=1, K<=0.3, Si<=0.2) [RHS<=0]` | #895, #907 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #898 `Ca <- (Al<=0.3, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #902 `Ca <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0) [RHS<=0]` | #901, #953, #973, #975, #981, #1006 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #1012 `Ca <- (Al<=0.1, ID<=3, Na<=0.2, Si<=0.1) [RHS<=0]` | #904 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #933 `Ca <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0]` | #963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #1030 `Ca <- (Al<=0, ID<=3, Na<=0) [RHS<=0]` | #936, #942, #961, #962, #1021, #1022, #1024, #1031, #1032 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #944 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0]` | #951 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #960 `Ca <- (Ba<=1, ID<=2, Mg<=0, Na<=0.1) [RHS<=0]` | #1005, #1011, #1019, #1020 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #1014 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #999 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #1001 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #1023 | condizione ridondante × 1 |
| RHS=Ba, soglia 3 | #1040 `Ba <- (Fe<=3) [RHS<=3]` | #1036, #1039 | sbilanciata × 2 |
| RHS=Ba, soglia 3 | #1038 `Ba <- (K<=0.3) [RHS<=3]` | #1042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1043 `Ba <- (Ca<=0, Si<=0.3) [RHS<=2]` | #1061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1045 `Ba <- (Ca<=2, Mg<=0.3, Si<=0.3) [RHS<=2]` | #1099 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1049 `Ba <- (Al<=0.2, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1095 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1050 `Ba <- (Al<=0.2, Ca<=2, Na<=0.3) [RHS<=2]` | #1091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1051 `Ba <- (K<=0, Mg<=0.3) [RHS<=2]` | #1084 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1056 `Ba <- (Al<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1057 `Ba <- (Al<=0.2, Si<=0.1, Type<=3) [RHS<=2]` | #1068 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1058 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #1066, #1082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1076 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.3) [RHS<=2]` | #1075, #1089 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083, #1093 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #1086 `Ba <- (Al<=0.1, Ca<=3, K<=0.3) [RHS<=2]` | #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1092 `Ba <- (Al<=0.3, K<=0.2, Na<=0.3) [RHS<=2]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1110 `Ba <- (K<=0.3, Si<=0.3) [RHS<=2]` | #1096 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1114 `Ba <- (Al<=0.3, ID<=3, Na<=0.3) [RHS<=1]` | #1152, #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #1115 `Ba <- (Ca<=2, Mg<=0.3, Si<=0.1) [RHS<=1]` | #1142 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1119 `Ba <- (Al<=0.3, Na<=0.1, Si<=0.3) [RHS<=1]` | #1198 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1123 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #1150 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1124 `Ba <- (Al<=0, K<=0.3, Si<=0.3) [RHS<=1]` | #1180 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1125 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #1185, #1196 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1145 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1127 `Ba <- (Al<=0.3, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #1156 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1129 `Ba <- (Al<=0.3, Ca<=0, Na<=0.3) [RHS<=1]` | #1158, #1188 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1138 `Ba <- (K<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1172 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1147 `Ba <- (Al<=0, Ca<=1, Mg<=0.3) [RHS<=1]` | #1184, #1195 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #1162 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #1155, #1182 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1163 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #1205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1176 `Ba <- (Al<=0.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1183 `Ba <- (Al<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1208 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #1221, #1230, #1242, #1253, #1257, #1275, #1277, #1279, #1301, #1304 | condizione ridondante × 10 |
| RHS=Ba, soglia 0 | #1246 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1254 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.3) [RHS<=0]` | #1269 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #1313 `Fe <- (Ba<=3) [RHS<=1]` | #1309, #1312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1321 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #1373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1347 `Fe <- (ID<=3, K<=0.3) [RHS<=0]` | #1327 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1344 `Fe <- (Al<=0.3, Si<=0.3, Type<=2) [RHS<=0]` | #1352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1426 `Type <- (Al<=0, Mg<=0.2, Si<=0.1) [RHS<=2]` | #1389, #1393, #1403, #1404, #1416, #1420, #1427 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1432 `Type <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1441 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #1442 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1456 `Type <- (Al<=0.3, ID<=3, Na<=0.2) [RHS<=0]` | #1469, #1490, #1505 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #1461 `Type <- (ID<=2, K<=0.3, Na<=0.3) [RHS<=0]` | #1457, #1459, #1501, #1502 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #1458 `Type <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=0]` | #1503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1460 `Type <- (ID<=3, K<=0.3, Na<=0.2) [RHS<=0]` | #1468, #1470, #1500 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1506 `Type <- (ID<=1, Na<=0.3, Si<=0.3) [RHS<=0]` | #1462, #1481 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #1463 `Type <- (Ca<=2, ID<=3, K<=0, Si<=0.2) [RHS<=0]` | #1482, #1504 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #1494 `Type <- (Al<=0.3, ID<=2, K<=0) [RHS<=0]` | #1471, #1499 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1483, #1491, #1496 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #1473 `Type <- (ID<=3, K<=0.3, Si<=0) [RHS<=0]` | #1489, #1507, #1509 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 0 | #1474 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1475 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1480 `Type <- (ID<=3, K<=0.3, Mg<=0, Si<=0.3) [RHS<=0]` | #1497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1495 `Type <- (ID<=2, K<=0.3, Mg<=0) [RHS<=0]` | #1492 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1493 `Type <- (Ca<=1, ID<=3, K<=0, Mg<=0.2) [RHS<=0]` | #1498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1309 | `Fe <- (Ca<=3) [RHS<=1]` | 1768 |
| 1315 | `Fe <- (Type<=3) [RHS<=1]` | 1676 |

Copertura: Cov(A→B) = 77.59%, Cov(B→A) = 83.82%; il minimo è 77.59%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1002 regole riduce il termine quadratico di circa **2.3 volte** ((1511/1002)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 520 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_5/soglia_3/rfd_potate_glass_86_5_soglia_3.csv`
