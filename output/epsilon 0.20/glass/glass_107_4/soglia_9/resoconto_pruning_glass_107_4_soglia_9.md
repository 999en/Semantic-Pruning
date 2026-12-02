# Potatura semantica delle RFD — glass_107_4, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_107_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 5408 |
| RFD rimosse | 6240 |
| Riduzione | 53.6% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 5408 |
| Cluster con più di una RFD | 1668 |
| Cluster da una sola RFD | 3740 |
| RFD con donor set vuoto (non fuse) | 2791 |
| Stima del fattore quadratico (iniziali/finali)^2 | 4.64x |

## Lettura del risultato

La riduzione è 53.6% (6240 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 1668 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 16 regole; rappresentante scelta: #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6848 | `Ca <- (Ba<=2, K<=0.9, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | 5 | 411 | 0.9016 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 6859 | `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=4]` | 4 | 383 | 1.7682 | 0.1117 | sbilanciata (somma distanze 1.7682 contro 0.8931) |
| 6938 | `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | 4 | 436 | 0.8931 | 0.0000 | **rappresentante** |

La regola #6848 ha 5 attributi LHS contro 4 di #6938, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=4. Cluster di 16 regole; rappresentante scelta: #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 6859 | `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=4]` | 4 | 383 | 1.7682 | 0.1117 | sbilanciata (somma distanze 1.7682 contro 0.8931) |
| 6938 | `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | 4 | 436 | 0.8931 | 0.0000 | **rappresentante** |
| 6939 | `Ca <- (K<=0.8, Mg<=0.7, Si<=0.9, Type<=4) [RHS<=4]` | 4 | 425 | 1.0408 | 0.0344 | sbilanciata (somma distanze 1.0408 contro 0.8931) |
| 6961 | `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9, Type<=1) [RHS<=4]` | 4 | 361 | 2.6379 | 0.1732 | sbilanciata (somma distanze 2.6379 contro 0.8931) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #6938 ha la somma di distanze minima (0.8931). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #6961 (2.6379). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #15 `Na <- (ID<=7, K<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.9]` | #16, #17, #21, #23, #38, #61, #62 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #42, #44 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #51 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #25, #33, #45 | condizione ridondante × 3 |
| RHS=Na, soglia 0.9 | #50 `Na <- (Al<=0.1, ID<=8, Si<=0.1) [RHS<=0.9]` | #32, #43 | condizione ridondante × 2 |
| RHS=Na, soglia 0.8 | #94 `Na <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.8]` | #65, #69, #79, #91 | condizione ridondante × 4 |
| RHS=Na, soglia 0.8 | #87 `Na <- (Al<=0, Si<=0, Type<=1) [RHS<=0.8]` | #68, #71, #72, #76, #78, #92, #93, #98, #104 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #109 `Na <- (Al<=0, Ca<=2, K<=0.1, Si<=0) [RHS<=0.7]` | #115, #128 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #246 `Mg <- (ID<=4, K<=0.1, Si<=0) [RHS<=0.9]` | #235, #236, #237, #239, #240, #242, #243, #244, #245, #247, #248, #249, #250, #251, #252, #253, #254, #255, #256, #257, #258, #259, #260, #261, #262, #263, #264, #265, #267, #268, #269, #270, #271, #278, #281, #288, #289, #291, #294, #295, #296, #297, #299, #303, #305, #309, #318, #323, #325, #327, #329, #334, #338, #341, #344, #347, #351, #352, #354, #357, #359, #361, #363, #366, #396, #404, #406, #412, #417, #422, #427, #436, #442, #445, #446, #447, #448, #449, #461, #466, #468, #474, #483 | condizione ridondante × 80; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.9 | #367 `Mg <- (Al<=0, Ba<=0, Ca<=2, Si<=0.2, Type<=0) [RHS<=0.9]` | #238, #279, #433 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #241 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.9]` | #293, #301, #314 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #298 `Mg <- (Al<=0, Ca<=0, Si<=0) [RHS<=0.9]` | #266, #272, #280, #287, #300, #304, #306, #317, #322, #324, #326, #328, #336, #339, #342, #345, #348, #353, #356, #358, #360, #362, #364, #387, #397, #405, #409, #414, #419, #424, #429, #437, #439, #440, #462, #464, #465, #479 | condizione ridondante × 38 |
| RHS=Mg, soglia 0.9 | #292 `Mg <- (Al<=0.4, Ca<=1, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #273, #490, #491 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #302 `Mg <- (Al<=0.3, ID<=9, K<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #274, #276, #283, #285, #371, #435 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #310 `Mg <- (Al<=0.3, ID<=5, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #275 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #407 `Mg <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #282, #286 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #402 `Mg <- (Al<=0, Ba<=0, Ca<=0, Si<=0.3) [RHS<=0.9]` | #284, #320, #333, #337, #340, #343, #346, #349, #365, #393, #430, #460 | condizione ridondante × 12 |
| RHS=Mg, soglia 0.9 | #335 `Mg <- (Ca<=0, K<=0.1, Na<=0, Type<=1) [RHS<=0.9]` | #307, #330, #350, #398, #403, #467 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #308 `Mg <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #390 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #312, #313, #385, #386 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #319 `Mg <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.9]` | #355, #376, #455, #459, #478 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.9 | #450 `Mg <- (Al<=0, ID<=8, K<=0, Type<=1) [RHS<=0.9]` | #321, #380, #469 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #476 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #331, #332, #477 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #401 `Mg <- (ID<=4, K<=0.1, Na<=0.5, Si<=0) [RHS<=0.9]` | #368, #369, #370, #394, #395, #411, #416, #421, #426, #444, #485, #486 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #389 `Mg <- (Ca<=1, ID<=9, Na<=0.3, Si<=0) [RHS<=0.9]` | #372, #374, #375, #377, #378, #379, #392, #399, #410, #415, #420, #425, #443, #457, #458, #471, #472, #484 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.9 | #391 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #373 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #388 `Mg <- (Ca<=1, ID<=5, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #383 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #408 `Mg <- (Al<=0, Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #413, #418, #423, #428, #431, #441, #482 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.9 | #438 `Mg <- (Al<=0, Ca<=0, Na<=0.9, Si<=0.6, Type<=3) [RHS<=0.9]` | #463, #473 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #456 `Mg <- (Al<=0.5, Ca<=1, ID<=8, Si<=0) [RHS<=0.9]` | #470, #488 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #492 `Mg <- (Al<=0, ID<=9, Na<=0) [RHS<=0.8]` | #494, #495, #497, #498, #499, #500, #501, #502, #503, #504, #505, #506, #507, #508, #509, #510, #511, #515, #517, #518, #519, #520, #522, #525, #526, #527, #531, #532, #533, #534, #535, #536, #537, #538, #539, #540, #544, #548, #550, #553, #554, #555, #557, #559, #560, #562, #564, #565, #566, #569, #570, #571, #572, #573, #574, #575, #577, #578, #579, #580, #589, #590, #591, #593, #595, #603, #605, #606, #607, #611, #612, #613, #616, #617, #618, #619, #621, #622, #623, #624, #627, #628, #629, #630, #631, #632, #633, #635, #636, #637, #638, #644, #645, #646, #647, #654, #655, #658, #659, #661, #662, #663, #669, #670, #676, #679 | condizione ridondante × 100; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Mg, soglia 0.8 | #493 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #549, #667 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #496 `Mg <- (Ca<=1, ID<=1, K<=0, Na<=0.9) [RHS<=0.8]` | #513, #529, #614 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #512 `Mg <- (Al<=0.4, ID<=2, K<=0, Na<=0.5) [RHS<=0.8]` | #528 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #514 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #547, #650 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #542 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #516 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #543 `Mg <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #521 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #546 `Mg <- (Al<=0.9, ID<=2, K<=0, Na<=0.5, Si<=0.9) [RHS<=0.8]` | #523, #530 | sbilanciata × 2 |
| RHS=Mg, soglia 0.8 | #552 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #587 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #568 `Mg <- (Al<=0.1, Ca<=0, K<=0, Na<=0.1) [RHS<=0.8]` | #556, #561, #583, #586, #599, #626, #643, #649, #657, #677 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #567 `Mg <- (ID<=9, K<=0, Na<=0) [RHS<=0.8]` | #558, #563, #581, #582, #584, #585, #596, #598, #600, #601, #602, #604, #608, #625, #639, #640, #641, #648, #653, #656, #664, #665, #678 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #666 `Mg <- (Al<=0, ID<=5, K<=0) [RHS<=0.8]` | #576, #597, #620, #634, #660 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.8 | #672 `Mg <- (Al<=0.7, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #588, #594, #671, #674 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #592 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #609, #615 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #652 `Mg <- (Al<=0.5, Ca<=1, ID<=1, K<=0) [RHS<=0.8]` | #642, #651, #668 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #673 `Mg <- (Al<=0.1, ID<=1, Na<=0.9, Si<=0.9) [RHS<=0.8]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #687 `Mg <- (ID<=3, K<=0.1, Si<=0) [RHS<=0.7]` | #680, #681, #685, #689, #691, #692, #693, #694, #695, #697, #698, #699, #700, #701, #702, #703, #704, #706, #707, #709, #710, #711, #714, #715, #717, #718, #722, #724, #728, #729, #730, #731, #733, #734, #735, #740, #741, #742, #743, #744, #747, #752, #755, #756, #757, #767, #769, #770, #777, #778, #779, #781, #787, #790, #792, #794, #795, #797 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #682 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.4) [RHS<=0.7]` | #746, #758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #684 `Mg <- (Ca<=1, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #705, #713 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.7 | #686 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #688, #690, #696, #727, #754, #788, #798 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #712 `Mg <- (Al<=0.4, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.7]` | #799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #725 `Mg <- (Al<=0.2, ID<=3, Si<=0) [RHS<=0.7]` | #716, #719, #732, #751, #762, #775 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.7 | #720 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #785 `Mg <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #721 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #723 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #726, #745, #776 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #748 `Mg <- (Ca<=0, ID<=8, Na<=0.2, Si<=0.9) [RHS<=0.7]` | #736, #737, #738, #739, #749, #759, #760, #763, #764, #765, #766, #768, #771, #800 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.7 | #772 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #773, #774, #793 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #780 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #786 `Mg <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #802 `Mg <- (Ca<=0, ID<=8, K<=0.1, Na<=0) [RHS<=0.6]` | #801, #803, #804, #806, #808, #810, #812, #814, #816, #818, #819, #820, #821, #822, #823, #824, #825, #826, #827, #830, #832, #834, #836, #838, #840, #843, #847, #849, #852, #854, #857, #859, #862, #864, #867, #869, #870, #871, #872, #875 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=Mg, soglia 0.6 | #805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #807, #809, #811, #813, #815, #817, #829, #831, #833, #835, #837, #839, #841, #846, #848, #851, #853, #856, #861, #866, #868, #874 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Mg, soglia 0.6 | #850 `Mg <- (Ca<=0, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #842, #844, #845, #855, #858, #860, #863, #865, #873, #877 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.5 | #878 `Mg <- (Al<=0, ID<=6, Na<=0) [RHS<=0.5]` | #879, #880, #881, #885, #886, #887, #889, #892, #896, #901, #905, #906, #907, #908, #909, #910, #911, #912, #913, #914, #918, #919, #920, #921, #923, #924, #936, #940, #942, #943, #945, #950, #955, #961, #966, #973, #978, #982, #987, #989, #996, #1001, #1003, #1004, #1005, #1006, #1007, #1008, #1010, #1013, #1020, #1024, #1025, #1027, #1029, #1030, #1031, #1032, #1033, #1034 | condizione ridondante × 55; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.5 | #882 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.5]` | #1011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #946 `Mg <- (ID<=1, K<=0, Na<=0.5) [RHS<=0.5]` | #883, #917, #925, #926, #931, #984, #992, #995, #1002 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #884 `Mg <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.5]` | #930, #971 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #998 `Mg <- (Ca<=0, Na<=0, Si<=0) [RHS<=0.5]` | #888, #894, #899, #903, #934, #938, #947, #951, #956, #962, #968, #975, #979, #990, #1015, #1023 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #944 `Mg <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.5]` | #890, #922 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #1016 `Mg <- (ID<=5, Na<=0, Si<=0.1) [RHS<=0.5]` | #891, #895, #900, #904, #935, #939, #948, #952, #958, #964, #969, #976, #980, #991, #999 | condizione ridondante × 15 |
| RHS=Mg, soglia 0.5 | #893 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.2) [RHS<=0.5]` | #897, #902, #933, #937, #941, #949, #953, #960, #965, #970, #977, #981, #993, #1000, #1019 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.5 | #932 `Mg <- (Al<=0.9, ID<=2, K<=0, Na<=0.5, Si<=0.7) [RHS<=0.5]` | #898 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #916 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #927 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #967 `Mg <- (Ca<=0, ID<=7, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #954, #957, #959, #963, #974, #985, #988, #994, #997, #1028 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.5 | #1017 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #986 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1009 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1037 `Mg <- (ID<=6, K<=0, Na<=0) [RHS<=0.4]` | #1035, #1036, #1038, #1039, #1040, #1041, #1042, #1043, #1044, #1045, #1046, #1047, #1048, #1049, #1050, #1052, #1053, #1054, #1055, #1056, #1057, #1059, #1060, #1061, #1062, #1064, #1065, #1066, #1067, #1069, #1071, #1072, #1081, #1082, #1083 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1078 `Mg <- (ID<=1, Na<=0.4, Si<=0.3) [RHS<=0.4]` | #1051 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #1058 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #1075 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1073 `Mg <- (Al<=0.7, ID<=2, K<=0, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #1063, #1085 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1068 `Mg <- (Fe<=0, ID<=1, Si<=0.1) [RHS<=0.4]` | #1076, #1084 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.4 | #1080 `Mg <- (Ca<=4, ID<=2, Na<=0) [RHS<=0.4]` | #1087 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1093 `Mg <- (ID<=1, Si<=0) [RHS<=0.3]` | #1088, #1089, #1090, #1091, #1094, #1095, #1096, #1097, #1098, #1099, #1100, #1101, #1102, #1103, #1104, #1105, #1106, #1107, #1109, #1112, #1115, #1121, #1122, #1126, #1132, #1136, #1141, #1144, #1147, #1151, #1156, #1158, #1163, #1184 | condizione ridondante × 34 |
| RHS=Mg, soglia 0.3 | #1092 `Mg <- (Ca<=2, ID<=1, K<=0.4, Si<=0.1) [RHS<=0.3]` | #1148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1123 `Mg <- (ID<=1, Na<=0) [RHS<=0.3]` | #1108, #1111, #1114, #1120, #1129, #1133, #1137, #1145, #1149, #1152, #1157, #1181 | condizione ridondante × 12 |
| RHS=Mg, soglia 0.3 | #1110 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #1127, #1146, #1159, #1160, #1177, #1178 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #1113 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #1161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1116 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #1153 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1117 `Mg <- (ID<=1, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=0.3]` | #1125, #1131, #1135, #1139, #1142, #1165, #1167, #1168, #1169, #1170, #1171, #1172, #1173, #1174 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 6 |
| RHS=Mg, soglia 0.3 | #1119 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1164 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #1124, #1130, #1134, #1138, #1140, #1143, #1150, #1155, #1185, #1187 | condizione ridondante × 10 |
| RHS=Mg, soglia 0.3 | #1188 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #1128 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1162 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #1186 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1176 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #1166 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1179 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #1257 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #1189, #1190, #1219 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #1193 `Mg <- (Ca<=0, ID<=5, K<=0, Na<=0) [RHS<=0.2]` | #1191, #1195, #1197, #1199, #1201, #1203, #1205, #1207, #1209, #1211, #1213, #1223, #1225, #1227, #1232, #1234, #1236, #1238, #1261 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.2 | #1253 `Mg <- (ID<=1, Na<=0.5, Si<=0) [RHS<=0.2]` | #1192, #1194, #1196, #1198, #1200, #1202, #1204, #1206, #1208, #1210, #1212, #1214, #1215, #1216, #1218, #1220, #1221, #1222, #1224, #1226, #1228, #1233, #1235, #1237, #1239, #1240, #1241, #1242, #1243, #1244, #1245, #1246, #1247, #1248, #1250, #1251, #1252, #1254, #1256, #1258, #1259, #1260, #1262, #1264, #1265 | condizione ridondante × 43; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.2 | #1217 `Mg <- (ID<=2, K<=0, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #1229, #1230, #1231, #1249, #1267 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.2 | #1255 `Mg <- (Al<=0.5, ID<=2, Na<=0, Si<=0.5) [RHS<=0.2]` | #1263 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #1268 `Mg <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #1269, #1270, #1271, #1272, #1273, #1274, #1276, #1277, #1278, #1279, #1280, #1281, #1282, #1283, #1284, #1285, #1286, #1287, #1288, #1289, #1290, #1291, #1292, #1293, #1294, #1295, #1296, #1297, #1298, #1299, #1300, #1301, #1302, #1303, #1304, #1305, #1306, #1307, #1308, #1309, #1310, #1311, #1312, #1313, #1314, #1315, #1316, #1317, #1318, #1319, #1320, #1322, #1323, #1324, #1326, #1328, #1329, #1330, #1331, #1332, #1333, #1335 | condizione ridondante × 57; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 0.1 | #1321 `Mg <- (Al<=0.5, ID<=1, Na<=0, Si<=0.5) [RHS<=0.1]` | #1334, #1336 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #1325 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #1327 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0 | #1337 `Mg <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #1338, #1339, #1340, #1341, #1342, #1343, #1344, #1345, #1346, #1347, #1348 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1350 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1620, #1640 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1351 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #1479, #1527, #1637 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1379 `Al <- (ID<=3, K<=0.4, Mg<=0.9, Si<=0.4) [RHS<=0.9]` | #1352, #1467, #1468, #1481, #1529, #1638 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1525 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #1355, #1478, #1587 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1356 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.3, Type<=0) [RHS<=0.9]` | #1477, #1484, #1584 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1357 `Al <- (Ca<=2, ID<=4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1662 `Al <- (Ca<=1, ID<=6, Na<=0.1) [RHS<=0.9]` | #1360 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1593 `Al <- (ID<=9, Mg<=0.2, Na<=0) [RHS<=0.9]` | #1361, #1369, #1399, #1607 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #1362 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #1522 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1363 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #1498, #1559, #1568, #1648, #1654 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1383 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #1365, #1367, #1464, #1526, #1538, #1562, #1564 | condizione ridondante × 7 |
| RHS=Al, soglia 0.9 | #1528 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1366, #1375, #1426 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1368 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #1424 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1370 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1422 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1667 `Al <- (ID<=7, Na<=0.4, Si<=0.2) [RHS<=0.9]` | #1372 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1517 `Al <- (ID<=8, K<=0.3, Si<=0) [RHS<=0.9]` | #1373, #1385, #1388, #1390, #1396, #1438, #1513, #1555, #1579, #1618, #1634, #1642, #1647, #1668 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #1535 `Al <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1374 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1471 `Al <- (ID<=7, K<=0.9, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1376, #1427, #1544, #1569 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1377 `Al <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1570 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1378 `Al <- (ID<=2, K<=0.4, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1465 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1380 `Al <- (ID<=7, K<=0, Mg<=0.9, Si<=0.6) [RHS<=0.9]` | #1382, #1432, #1561 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1516 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #1381 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1583 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #1384, #1511, #1540, #1566, #1659 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1393 `Al <- (Ca<=1, Mg<=0.9, Na<=0, Si<=0.5) [RHS<=0.9]` | #1400, #1493, #1547 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1460 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #1397 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1401 `Al <- (Ca<=1, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #1608 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1402 `Al <- (Ba<=2, ID<=1, Si<=0.6) [RHS<=0.9]` | #1445, #1514, #1665 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #1441 `Al <- (K<=0.9, Mg<=0, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.9]` | #1406, #1623 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1407 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #1501, #1578 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1443 `Al <- (K<=0.9, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #1408, #1625 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1442 `Al <- (K<=0.9, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #1409, #1624 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1410 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #1626 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1574 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #1412, #1444, #1552, #1572, #1628 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #1448 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #1414, #1509 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1418 `Al <- (Ca<=1, K<=0.4, Mg<=0, Si<=0.1, Type<=3) [RHS<=0.9]` | #1629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1428 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #1497, #1548, #1575, #1598 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1430 `Al <- (Ca<=1, K<=0.2, Si<=0, Type<=3) [RHS<=0.9]` | #1455, #1491 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1435 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #1595, #1650 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1610 `Al <- (ID<=7, K<=0.9, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #1436, #1439, #1489, #1657 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1469 `Al <- (ID<=7, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #1485 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1542 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1470, #1487, #1536, #1541 | sbilanciata × 4 |
| RHS=Al, soglia 0.9 | #1472 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1474, #1476 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #1520 `Al <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1473, #1523, #1585 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1475 `Al <- (ID<=7, K<=0.9, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #1543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1482 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #1615 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1483 `Al <- (Ba<=0, ID<=8, Mg<=0.3, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1503 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.2, Type<=4) [RHS<=0.9]` | #1674 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1666 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #1506, #1521 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #1661 `Al <- (Ca<=2, ID<=4, Na<=0.2) [RHS<=0.9]` | #1507 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1580 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #1512, #1581, #1646, #1677, #1678 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1515 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #1553, #1554, #1557 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #1531 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1539, #1565 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #1537 `Al <- (Ca<=1, ID<=9, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=0.9]` | #1571 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1567 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #1545 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1549 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #1576, #1653 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1577 `Al <- (K<=0.7, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #1651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1635 `Al <- (Mg<=0.9, Na<=0.2, Si<=0) [RHS<=0.9]` | #1589 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #1591 `Al <- (ID<=1, Mg<=0.9, Na<=0.3) [RHS<=0.9]` | #1649, #1670 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #1611 `Al <- (ID<=8, K<=0.4, Na<=0.8, Si<=0.1) [RHS<=0.9]` | #1613 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1614 `Al <- (Ba<=0, ID<=8, K<=0.4, Mg<=0.9, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #1616 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #1669 `Al <- (ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1773 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #1681, #1760, #1789 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1737 `Al <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.8]` | #1682, #1788 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1685 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.4) [RHS<=0.8]` | #1745, #1815 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1686 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Si<=0) [RHS<=0.8]` | #1709, #1742, #1747, #1748, #1749, #1754, #1776, #1778, #1802, #1826, #1829, #1837, #1839, #1842, #1865, #1867, #1871, #1872, #1875, #1878 | a parità di distanza, si tiene la prima nell'ordine del file × 11; condizione ridondante × 9 |
| RHS=Al, soglia 0.8 | #1687 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #1695, #1844 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1688 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #1696, #1846 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1699 `Al <- (ID<=7, K<=0, Mg<=0.9, Na<=0.3) [RHS<=0.8]` | #1690, #1899 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1692 `Al <- (Ca<=2, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #1698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1694 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #1697, #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1809 `Al <- (ID<=7, K<=0.9, Na<=0) [RHS<=0.8]` | #1700, #1717, #1770, #1801, #1810, #1855, #1913, #1926 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1793 `Al <- (K<=0, Na<=0, Type<=0) [RHS<=0.8]` | #1701, #1727, #1768, #1794, #1833, #1884 | condizione ridondante × 6 |
| RHS=Al, soglia 0.8 | #1702 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.6) [RHS<=0.8]` | #1732, #1763, #1870, #1887, #1907 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.8 | #1703 `Al <- (Ca<=1, ID<=9, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.8]` | #1711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1873 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #1704, #1739, #1811, #1847, #1848, #1886, #1888, #1898, #1905, #1906 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Al, soglia 0.8 | #1705 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1714, #1715, #1722, #1723, #1733, #1735, #1736, #1762, #1790, #1791, #1891, #1894, #1897, #1912 | condizione ridondante × 8; sbilanciata × 6 |
| RHS=Al, soglia 0.8 | #1710 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1892, #1910 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1712 `Al <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #1724, #1734, #1792, #1896 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1718 `Al <- (K<=0.9, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1721, #1775, #1816, #1838, #1866 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1719 `Al <- (K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.8]` | #1765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1720 `Al <- (K<=0, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.8]` | #1834 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1766 `Al <- (Ca<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #1725, #1831, #1925 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1728 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1769 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1729 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #1783, #1784 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.8 | #1740 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #1812 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1741 `Al <- (ID<=1, K<=0.9, Si<=0.1, Type<=0) [RHS<=0.8]` | #1853, #1916, #1919 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1751 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #1803, #1860 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1752 `Al <- (Ca<=2, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #1932 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #1890 `Al <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #1761 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #1771 `Al <- (Ba<=1, Mg<=0, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #1828, #1835, #1861 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.8 | #1929 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #1777, #1787 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1795 `Al <- (Ba<=0, ID<=3, K<=0.9, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #1799, #1800 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1879 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #1804, #1900, #1928 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1877 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #1806, #1889 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #1807 `Al <- (ID<=1, K<=0.9, Na<=0.3) [RHS<=0.8]` | #1814, #1927 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1820 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.6) [RHS<=0.8]` | #1852, #1915 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #1914 `Al <- (Ba<=1, ID<=3, Na<=0.2, Si<=0.6) [RHS<=0.8]` | #1821, #1851 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #1854 `Al <- (ID<=9, K<=0.9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #1822, #1845, #1917 | sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #1885 `Al <- (Ba<=1, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1840, #1841, #1868 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #1908 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #1858, #1895, #1911 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2028 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #1934 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1935 `Al <- (Ba<=0, K<=0.2, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.7]` | #2006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1936 `Al <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.5, Si<=0.2, Type<=0) [RHS<=0.7]` | #1939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1990 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #1937 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1991 `Al <- (Ba<=0, K<=0, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.7]` | #1938, #1940 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1941 `Al <- (Ba<=1, ID<=7, Mg<=0.2, Si<=0) [RHS<=0.7]` | #1997, #2000, #2137, #2152, #2186 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1943 `Al <- (Ba<=1, ID<=1, Mg<=0, Si<=0.3) [RHS<=0.7]` | #1998, #2001, #2123 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2016 `Al <- (Ba<=0, ID<=8, K<=0.3, Na<=0.2, Si<=0.9) [RHS<=0.7]` | #1945, #2012 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1946 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #2096 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1950 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #1977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1954 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.3, Si<=0.6) [RHS<=0.7]` | #2014, #2122 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1955 `Al <- (Ba<=1, Fe<=0, ID<=1, Si<=0.1, Type<=0) [RHS<=0.7]` | #2081, #2142, #2206 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #1956 `Al <- (Ba<=0, ID<=9, K<=0.4, Na<=0) [RHS<=0.7]` | #2049, #2064, #2069, #2093, #2133, #2134, #2145, #2146, #2199, #2208, #2209, #2216, #2218 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #1958 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #2151, #2183 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1959 `Al <- (Ca<=1, ID<=9, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.7]` | #1980, #2036 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2187 `Al <- (Ba<=1, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #1962, #1971, #1981, #2037, #2153, #2167 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1972 `Al <- (Ca<=2, ID<=7, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #1963, #1982, #2038, #2159, #2189 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1964 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #2155, #2191 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1965 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #2165, #2193, #2202 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #1969 `Al <- (Ca<=2, ID<=4, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=0.7]` | #2163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1973 `Al <- (Ca<=2, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2164, #2203 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1978 `Al <- (K<=0, Na<=0, Si<=0.7, Type<=0) [RHS<=0.7]` | #2025, #2087, #2091, #2124 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #1983 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.1, Type<=2) [RHS<=0.7]` | #2032, #2175 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #1989 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0.7]` | #2149, #2223 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #1994 `Al <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #1992, #2022 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2041 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.9, Na<=0.3) [RHS<=0.7]` | #1993, #2020 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #1995 `Al <- (ID<=1, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.7]` | #2058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #1996 `Al <- (ID<=2, K<=0.3, Si<=0.1, Type<=0) [RHS<=0.7]` | #2060, #2111, #2150, #2166, #2201 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2002 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0.7]` | #2050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2027 `Al <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #2090, #2127 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2190 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #2039, #2143 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2135 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #2052, #2097, #2147, #2156, #2168, #2192, #2227 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2118 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #2054, #2148, #2169, #2194 | condizione ridondante × 4 |
| RHS=Al, soglia 0.7 | #2056 `Al <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=0.7]` | #2061, #2221 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2071 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2106, #2212 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #2110 `Al <- (ID<=9, K<=0.9, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #2072, #2214 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #2073 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #2109, #2195, #2211 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2107 `Al <- (ID<=9, K<=0.9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #2074, #2103, #2213 | sbilanciata × 3 |
| RHS=Al, soglia 0.7 | #2079 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #2100, #2101, #2210 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #2102 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2083, #2085, #2105, #2157, #2158, #2224, #2229 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2098 `Al <- (ID<=7, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #2084, #2154, #2225 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #2113 `Al <- (ID<=7, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.7]` | #2086 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #2094 `Al <- (ID<=9, K<=0.1, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2104 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2188 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #2121, #2144 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #2140 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #2205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #2162 `Al <- (ID<=9, K<=0.9, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #2184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2230 `Al <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #2233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2290 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #2231, #2232, #2239 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2263 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Si<=0.6) [RHS<=0.6]` | #2236, #2246, #2305, #2306, #2309, #2311, #2313, #2317, #2318, #2393, #2394, #2421, #2433, #2434, #2466, #2468 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=Al, soglia 0.6 | #2292 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #2237, #2240 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2368 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2254, #2259, #2267, #2286, #2354, #2409, #2456, #2482 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #2370 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #2256, #2258, #2288 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2257 `Al <- (ID<=2, K<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #2266, #2355, #2392, #2437, #2525, #2528 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #2297 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #2262, #2310, #2399, #2420, #2475, #2502, #2538, #2542 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2268 `Al <- (Ca<=2, ID<=5, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #2328, #2391, #2481, #2512 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2271 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #2460, #2489 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #2274 `Al <- (Ca<=2, ID<=9, Mg<=0.9, Na<=0, Si<=0.2) [RHS<=0.6]` | #2357, #2457, #2485 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2467 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0.6]` | #2280, #2484, #2510 | sbilanciata × 3 |
| RHS=Al, soglia 0.6 | #2284 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #2315, #2316 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2448 `Al <- (Ba<=0, Na<=0.2, Si<=0, Type<=0) [RHS<=0.6]` | #2291, #2294, #2335 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #2296 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #2472, #2539 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2298 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #2373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2366 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #2308, #2329, #2330, #2411, #2526 | condizione ridondante × 5 |
| RHS=Al, soglia 0.6 | #2337 `Al <- (Ba<=0, Ca<=2, ID<=1, Si<=0.1) [RHS<=0.6]` | #2312, #2474, #2520, #2541 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #2331 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #2340 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2332 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #2395 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2495 `Al <- (Ba<=0, ID<=8, Mg<=0, Na<=0.5, Si<=0.3) [RHS<=0.6]` | #2345, #2396 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2496 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #2346, #2440 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2497 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #2347, #2442 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2501 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #2348, #2443, #2503 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2500 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #2350, #2446 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2353 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #2389, #2390 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2356 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #2529 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2367 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #2408 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2381 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2382 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #2407, #2504, #2521 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #2383 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0) [RHS<=0.6]` | #2405, #2410, #2522 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #2403 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #2458, #2469 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #2436 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #2524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #2486 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #2491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2658 `Al <- (ID<=1, K<=0, Na<=0.3) [RHS<=0.5]` | #2553, #2556, #2574, #2613, #2620, #2622, #2625, #2657, #2660, #2675, #2678, #2683, #2692, #2695, #2696, #2706, #2707, #2731, #2782 | condizione ridondante × 19 |
| RHS=Al, soglia 0.5 | #2572 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #2576, #2609 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2573 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.5]` | #2589, #2599, #2600, #2610, #2754, #2756, #2757 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2575 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #2651, #2717, #2740 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2577 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #2587, #2732, #2744 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2768 `Al <- (Ba<=0, ID<=1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #2580, #2624, #2674, #2702, #2743, #2761, #2783 | condizione ridondante × 7 |
| RHS=Al, soglia 0.5 | #2581 `Al <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #2588, #2652, #2656, #2700, #2719, #2741, #2755 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2586 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #2739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2590 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #2722, #2738 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2668 `Al <- (Ca<=2, ID<=6, Na<=0.2, Si<=0) [RHS<=0.5]` | #2596, #2598, #2682, #2685, #2693, #2724, #2726, #2733, #2735, #2753, #2766 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #2602 `Al <- (Ca<=2, ID<=5, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2728, #2760 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2633 `Al <- (Ba<=0, Mg<=0, Na<=0.2, Si<=0.1, Type<=0) [RHS<=0.5]` | #2647 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #2670 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2649, #2690, #2730, #2748, #2749, #2763, #2767 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #2689 `Al <- (ID<=8, K<=0, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #2676, #2727, #2729 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #2679 `Al <- (ID<=9, K<=0, Na<=0.1, Si<=0.2) [RHS<=0.5]` | #2687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2705 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.2, Mg<=0.1, Si<=0.4) [RHS<=0.5]` | #2781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #2742 `Al <- (Ba<=0, ID<=9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2709, #2784 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #2720 `Al <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #2758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2859 `Al <- (ID<=8, K<=0.2, Na<=0.2, Si<=0) [RHS<=0.4]` | #2792, #2862, #2881, #2884, #2886, #2889, #2890, #2894, #2900, #2905 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2793 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #2882, #2906 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2794 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #2815 `Al <- (Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.2) [RHS<=0.4]` | #2838, #2842, #2867, #2872, #2874, #2935 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #2899 `Al <- (ID<=2, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #2937 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #2969, #2975, #2976 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.3 | #2945 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #2972, #2980 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3112 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3100, #3123, #3124, #3267, #3269 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3101 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #3115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3103 `Si <- (Ca<=1, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #3116, #3190, #3251 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3294 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3106, #3107 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3108 `Si <- (Ca<=4, ID<=1, Mg<=0, Na<=0.6) [RHS<=0.9]` | #3109, #3111, #3113, #3117, #3119, #3120, #3122, #3215, #3259, #3261 | a parità di distanza, si tiene la prima nell'ordine del file × 9; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3110 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #3118, #3260 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3114 `Si <- (ID<=9, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #3147 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3125 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3137 `Si <- (Al<=0.2, Ca<=3, ID<=1, K<=0, Mg<=0.3) [RHS<=0.9]` | #3148, #3180, #3183, #3213 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3140 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3173 `Si <- (Al<=0.1, Ca<=0, ID<=8, K<=0.3, Na<=0.5) [RHS<=0.9]` | #3142, #3146, #3150, #3151, #3152, #3153, #3155, #3159, #3160, #3176, #3185, #3287, #3298, #3300, #3301 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3145 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3161 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0, Na<=0.7) [RHS<=0.9]` | #3221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3258 `Si <- (Al<=0, ID<=3, Mg<=0.9, Na<=0.9) [RHS<=0.9]` | #3162, #3207, #3219, #3265, #3266, #3268 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #3165 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3244 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3168 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3240, #3250, #3307 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3270 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3170, #3204 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #3171 `Si <- (Al<=0, Ca<=1, ID<=8, K<=0.3, Na<=0.5) [RHS<=0.9]` | #3228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3178 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0, Na<=0.3) [RHS<=0.9]` | #3184, #3217 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #3339 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #3179, #3218 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3192 `Si <- (Al<=0.2, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.9]` | #3226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3249 `Si <- (Al<=0.2, K<=0.2, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3193, #3278, #3310, #3311 | condizione ridondante × 4 |
| RHS=Si, soglia 0.9 | #3248 `Si <- (Al<=0.7, K<=0.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #3194, #3291 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3274 `Si <- (Ca<=3, K<=0, Mg<=0, Na<=0.2) [RHS<=0.9]` | #3205, #3330 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3235 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #3236, #3281 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3254 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.9]` | #3304 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3264 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3535 `Si <- (ID<=5, K<=0.3, Na<=0) [RHS<=0.8]` | #3351, #3364, #3374, #3515, #3536 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3533 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3354, #3366 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3355 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.1) [RHS<=0.8]` | #3431, #3610 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3423 `Si <- (Al<=0.1, Ca<=0, ID<=4, K<=0.3, Na<=0.5) [RHS<=0.8]` | #3361, #3380, #3382, #3386, #3435, #3519, #3529, #3566, #3568, #3569, #3571, #3595, #3598 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3363 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3370, #3493 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3369 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3371 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3607 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3462 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3388 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3403 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #3392, #3456, #3483 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #3394 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3399, #3400, #3530 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3465 `Si <- (Al<=0.1, ID<=4, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3395, #3430, #3469 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3404 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #3396, #3491 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3429 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.3, Na<=0.3) [RHS<=0.8]` | #3627 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3502 `Si <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3434, #3458 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3453 `Si <- (Ba<=0, Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.8]` | #3485, #3591 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3454 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #3489, #3563, #3592 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3492 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.6) [RHS<=0.8]` | #3457 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3500 `Si <- (Al<=0, ID<=6, Mg<=0.5, Na<=0.6) [RHS<=0.8]` | #3459, #3503, #3507 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3480 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3548 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3481 `Si <- (Ba<=0, ID<=9, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #3546 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3496 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3499 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3618 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3532 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3542 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #3543, #3544, #3561, #3562, #3586, #3587, #3599 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.8 | #3545 `Si <- (Al<=0.3, Ba<=0, ID<=4, K<=0, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3589, #3600 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #3550 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3559 `Si <- (Al<=0.2, Ba<=0, ID<=2, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=0.8]` | #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3638 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.1) [RHS<=0.7]` | #3642, #3684 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #3702 `Si <- (Ba<=0, ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0.7]` | #3647, #3652, #3703 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3658 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #3648, #3650, #3651, #3666, #3670 | condizione ridondante × 5 |
| RHS=Si, soglia 0.7 | #3673 `Si <- (Al<=0.3, Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.7]` | #3655, #3667, #3681, #3685, #3704 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #3671 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3708 `Si <- (Al<=0.1, ID<=9, Mg<=0, Na<=0.3) [RHS<=0.7]` | #3682 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #3715 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #3734, #3736, #3737, #3739, #3745, #3747, #3757, #3761, #3763 | condizione ridondante × 9 |
| RHS=Si, soglia 0.6 | #3717 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #3720, #3723, #3729 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.6 | #3719 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #3725, #3730 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3756 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #3758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3775 `Si <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0) [RHS<=0.5]` | #3770, #3778, #3801, #3805, #3819, #3823, #3838, #3841 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Si, soglia 0.5 | #3782 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #3792, #3793, #3804, #3816, #3829 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #3875 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0) [RHS<=0.4]` | #3854, #3855, #3856, #3858, #3861, #3865, #3866, #3867, #3871, #3872, #3873, #3881, #3887 | condizione ridondante × 13 |
| RHS=K, soglia 0.9 | #3953 `K <- (Al<=0.8, Ba<=0, Mg<=0.9, Na<=0.6, Type<=3) [RHS<=0.9]` | #3930, #3956, #3969, #3986, #3987, #3989, #3993 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3936, #3937, #3938, #3939, #3940, #3942, #3950, #3958, #3979, #3998, #3999, #4018, #4020, #4029 | condizione ridondante × 14 |
| RHS=K, soglia 0.9 | #4000 `K <- (Ca<=1, Na<=0.9, Si<=0.5, Type<=4) [RHS<=0.9]` | #3941, #3949, #3960, #4003, #4004, #4017, #4019 | sbilanciata × 7 |
| RHS=K, soglia 0.9 | #3984 `K <- (Al<=0.5, Ca<=0, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3944, #3945 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3947 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #4025 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3966 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=0.9) [RHS<=0.9]` | #3951, #3955, #3967, #3975, #3977, #3990 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3978 `K <- (Al<=0.8, Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=0.9]` | #3952, #3994 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #4009 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.9) [RHS<=0.9]` | #3954, #3964, #3974 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3957 `K <- (Ba<=0, Si<=0) [RHS<=0.9]` | #4006, #4022 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #4002 `K <- (Al<=0.3, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.9]` | #3959, #4014 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #3982 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #3961, #4028 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3963 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #3997 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3965 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #3976, #3991, #3992 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3981 `K <- (Ca<=0, Mg<=0.9, Na<=0.9) [RHS<=0.9]` | #3968, #3988, #4015, #4016 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4024 `K <- (Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.9]` | #3971, #4026 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3983, #4023 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3985 `K <- (Al<=0.4, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.9]` | #4001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4007 `K <- (Al<=0.5, Ca<=1, Si<=0.5, Type<=5) [RHS<=0.9]` | #4010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4008 `K <- (Al<=0.3, Ca<=1, Si<=0.6, Type<=5) [RHS<=0.9]` | #4013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4011 `K <- (Al<=0.7, Ba<=2, Ca<=1, Si<=0.5) [RHS<=0.9]` | #4012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4031 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #4282 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4034 `K <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #4050, #4124, #4125 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4036 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #4161 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4166 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #4038, #4177, #4232 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4145 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.9) [RHS<=0.8]` | #4039, #4082, #4147, #4155, #4157, #4176, #4206 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4086 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #4041, #4088, #4218, #4220, #4245, #4246 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4043 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #4197 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4044, #4129, #4284 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4134 `K <- (Ba<=0, Na<=0.9, Si<=0.1, Type<=2) [RHS<=0.8]` | #4045, #4084, #4135, #4207 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4046 `K <- (Al<=0.9, Ba<=0, Si<=0) [RHS<=0.8]` | #4208, #4236, #4237, #4239 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4063 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #4047, #4057, #4114, #4120, #4148, #4162, #4189 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4169 `K <- (Al<=0.1, Ca<=1, Na<=0.8, Type<=4) [RHS<=0.8]` | #4048, #4053, #4247 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4154 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=0.8]` | #4049, #4119, #4158, #4188 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4051, #4056, #4059, #4235, #4255, #4273 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4052 `K <- (Al<=0.8, Ba<=0, Ca<=2, Na<=0.4, Type<=1) [RHS<=0.8]` | #4184, #4227 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4170 `K <- (Al<=0, Ca<=1, Na<=0.9, Type<=4) [RHS<=0.8]` | #4054 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4241 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #4055 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4058 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #4079, #4083, #4172 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4060 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #4242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4061 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #4115, #4173, #4192, #4225, #4228 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #4062 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #4112, #4113, #4121, #4180, #4190, #4224 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4064 `K <- (Al<=0.9, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.8]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4065 `K <- (Ca<=2, Mg<=0.6, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4097, #4101, #4130, #4156, #4275, #4276 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4066 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.5) [RHS<=0.8]` | #4138 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4067 `K <- (Ca<=0, Na<=0.1) [RHS<=0.8]` | #4109, #4215, #4222, #4264 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4068, #4069, #4193, #4251, #4260, #4274 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #4070 `K <- (Ba<=0, Ca<=2, ID<=8, Mg<=0.2) [RHS<=0.8]` | #4091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4071 `K <- (Ba<=0, Ca<=2, ID<=7, Mg<=0.9) [RHS<=0.8]` | #4089, #4266 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4074 `K <- (Ba<=0, ID<=2, Si<=0.9) [RHS<=0.8]` | #4072, #4204 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4073 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #4205, #4279 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4078 `K <- (Al<=0, Ca<=1, Si<=0.9) [RHS<=0.8]` | #4098 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4270 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #4080, #4171 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4271 `K <- (Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=0.8]` | #4081, #4272 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4087 `K <- (Ba<=1, Ca<=1, ID<=9, Si<=0.9) [RHS<=0.8]` | #4103, #4259 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4090 `K <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.8]` | #4151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4092 `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | #4153, #4211 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4093 `K <- (Ba<=0, Ca<=2, ID<=8, Na<=0.9) [RHS<=0.8]` | #4136, #4212 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4233 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #4099, #4254 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4142 `K <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #4100, #4102, #4141, #4244, #4281 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4116 `K <- (Al<=0.9, Ba<=0, Mg<=0.9, Na<=0.1, Type<=5) [RHS<=0.8]` | #4107, #4186, #4199, #4200 | sbilanciata × 4 |
| RHS=K, soglia 0.8 | #4117 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.9, Type<=4) [RHS<=0.8]` | #4181, #4182 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4118 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #4159, #4187 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4131 `K <- (Ba<=1, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #4126, #4234 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4127 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #4133 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4221 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #4137, #4267 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4210 `K <- (Al<=0.4, Ca<=1, ID<=9, Type<=0) [RHS<=0.8]` | #4144, #4268 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4150 `K <- (Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4163 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #4174 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4164 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Si<=0.9) [RHS<=0.8]` | #4231 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4165 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4167 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #4178, #4179 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #4238 `K <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.8]` | #4168, #4249 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4185 `K <- (Al<=0.6, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #4226 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4195 `K <- (Ca<=0, Mg<=0.5, Na<=0.9) [RHS<=0.8]` | #4209, #4252, #4253 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4243 `K <- (Al<=0.8, Ba<=1, Ca<=1, Na<=0.1) [RHS<=0.8]` | #4202 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4214 `K <- (Al<=0.9, Ca<=0, ID<=3) [RHS<=0.8]` | #4258 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4257 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4263 `K <- (Al<=0.9, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #4256 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4285 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #4333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4334 `K <- (Ba<=0, Fe<=0, ID<=6, Mg<=0.9, Si<=0.8) [RHS<=0.7]` | #4286, #4572 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4289 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4426 `K <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4290, #4412, #4413, #4500, #4503, #4513, #4520, #4521, #4653 | condizione ridondante × 9 |
| RHS=K, soglia 0.7 | #4544 `K <- (Al<=0.4, Ca<=1, ID<=9, Si<=0.2) [RHS<=0.7]` | #4291 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4427 `K <- (Ca<=2, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4292, #4414, #4515, #4516, #4522 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4293 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #4416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4295 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.9) [RHS<=0.7]` | #4504 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4430, #4506, #4507, #4616, #4652 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4297 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.9) [RHS<=0.7]` | #4658, #4711 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4298, #4553, #4598 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4636 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #4300, #4395, #4434, #4630, #4673 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4524 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4) [RHS<=0.7]` | #4301, #4366, #4529, #4557, #4567, #4570, #4575, #4663 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4302 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #4577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4303 `K <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.9, Si<=0.4) [RHS<=0.7]` | #4622 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4304 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #4509, #4514, #4655 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4376, #4457, #4602 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4306 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4328, #4633 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4307 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #4456 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4308 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #4455, #4581 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4618 `K <- (Al<=0.2, Ca<=0, ID<=9) [RHS<=0.7]` | #4310, #4311, #4312, #4313, #4315, #4322, #4323, #4335, #4353, #4373, #4392, #4402, #4422, #4423, #4447, #4467, #4486, #4530, #4531, #4542, #4551, #4552, #4555, #4580, #4614, #4620, #4628, #4683, #4730, #4731 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #4314 `K <- (Ca<=1, ID<=4, Mg<=0.7, Na<=0.9) [RHS<=0.7]` | #4586 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4383 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #4316, #4318, #4381, #4384, #4549 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4380 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #4317, #4319 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4324 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #4320, #4342, #4393, #4401, #4481, #4608, #4634, #4644, #4667, #4668, #4694, #4703, #4734, #4735 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.7 | #4321 `K <- (Al<=0.6, Ba<=0, Si<=0.1, Type<=2) [RHS<=0.7]` | #4631 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4538 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #4326, #4502, #4534 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4645 `K <- (Al<=0.1, Ca<=1, Si<=0.9, Type<=0) [RHS<=0.7]` | #4327 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4563 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4329, #4568, #4603 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4330 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.6, Type<=4) [RHS<=0.7]` | #4435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4394 `K <- (Al<=0.2, Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #4331 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4650 `K <- (Ba<=0, Ca<=2, ID<=6, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4336, #4508, #4590 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4388 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #4337, #4355, #4473, #4487, #4612 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4582 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #4338, #4684, #4688 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4339 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=0.7, Type<=4) [RHS<=0.7]` | #4340, #4625, #4685, #4686, #4690 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4341 `K <- (Al<=0.5, Ca<=1, Fe<=0, Si<=0.3, Type<=4) [RHS<=0.7]` | #4691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4344 `K <- (Ca<=1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4349, #4433, #4474, #4646, #4692 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4345 `K <- (Ca<=1, Mg<=0.2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4351 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4346 `K <- (Ca<=1, Mg<=0.5, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4347 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #4352, #4664, #4716 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4719 `K <- (Ca<=0, Na<=0.5, Si<=0.9) [RHS<=0.7]` | #4348, #4498 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4721 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #4350, #4407, #4647, #4693 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4354 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #4385, #4462, #4488 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4356 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #4706 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4357 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #4398, #4399, #4436 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4358 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #4678 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4359 `K <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0.7]` | #4375, #4400, #4403, #4490, #4554 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #4360 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #4361, #4382, #4396, #4468, #4584 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4363 `K <- (Ba<=0, ID<=1, Si<=0.9) [RHS<=0.7]` | #4463, #4624 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4523 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #4365, #4574, #4576 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4367 `K <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.3, Type<=0) [RHS<=0.7]` | #4378, #4601, #4629 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4369 `K <- (Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0.7]` | #4368, #4377, #4604 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #4587 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #4370, #4371, #4421, #4465, #4475, #4526, #4528, #4559, #4606, #4648, #4656, #4665, #4666, #4714 | condizione ridondante × 14 |
| RHS=K, soglia 0.7 | #4617 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.6, Si<=0.3) [RHS<=0.7]` | #4372, #4626, #4627 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4379 `K <- (Ba<=0, Ca<=3, Na<=0.9, Si<=0.2, Type<=0) [RHS<=0.7]` | #4605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4386 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.7]` | #4550 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4539 `K <- (Ba<=0, ID<=2, Si<=0.9, Type<=0) [RHS<=0.7]` | #4387, #4505, #4533, #4724 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4443 `K <- (Al<=0.9, Ba<=0, Fe<=0, ID<=5, Mg<=0.9) [RHS<=0.7]` | #4389, #4517 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4448 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #4391, #4442 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4397 `K <- (Al<=0.4, Ca<=1, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4571 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4404 `K <- (Al<=0.4, Ca<=1, Na<=0.8, Si<=0.3) [RHS<=0.7]` | #4495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4418 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4460 `K <- (Al<=0.1, Na<=0.4, Si<=0.2, Type<=1) [RHS<=0.7]` | #4406, #4717 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4609 `K <- (Al<=0.3, Ca<=0, Mg<=0.5) [RHS<=0.7]` | #4408, #4451, #4492, #4583, #4588, #4696, #4700, #4701, #4708, #4709, #4710, #4723, #4732 | condizione ridondante × 13 |
| RHS=K, soglia 0.7 | #4409 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #4444, #4452 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4450 `K <- (Ba<=0, Ca<=3, Fe<=0, ID<=2) [RHS<=0.7]` | #4410, #4454 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4540 `K <- (Al<=0.2, Ca<=1, ID<=7, Si<=0.9) [RHS<=0.7]` | #4415, #4615 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4713 `K <- (Ba<=0, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=0.7]` | #4417, #4459, #4715 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4420 `K <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #4476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4424 `K <- (Ca<=1, ID<=6, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4425 `K <- (Ca<=1, ID<=9, Na<=0.9, Si<=0.4) [RHS<=0.7]` | #4429, #4469, #4657 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4623 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9, Si<=0.5) [RHS<=0.7]` | #4431 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4494 `K <- (Al<=0.2, Ca<=1, Mg<=0.9, Si<=0.9) [RHS<=0.7]` | #4432, #4479 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4437 `K <- (Al<=0.1, Ba<=1, Ca<=5, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4594 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4438 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #4566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4561 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #4439, #4564, #4569 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4446 `K <- (Ca<=1, ID<=1, Si<=0.9) [RHS<=0.7]` | #4619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4449 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=3) [RHS<=0.7]` | #4453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4458 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #4483 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4722 `K <- (Ca<=2, Na<=0.4, Si<=0) [RHS<=0.7]` | #4461, #4632, #4642, #4649, #4680, #4695 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #4480 `K <- (Al<=0.5, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4466, #4662 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4477 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #4661 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4491 `K <- (Ca<=1, Fe<=0, ID<=3, Mg<=0.9, Na<=0.9) [RHS<=0.7]` | #4493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4496 `K <- (Al<=0.3, Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.7]` | #4638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4675 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #4497, #4558, #4592, #4595, #4639 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4501 `K <- (Ba<=1, ID<=9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #4519, #4654 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4511 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #4510, #4512 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4525 `K <- (Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.2) [RHS<=0.7]` | #4591, #4593 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4726 `K <- (Ba<=0, ID<=9, Na<=0.9, Si<=0.2) [RHS<=0.7]` | #4532, #4537, #4597 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4535 `K <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #4536, #4599 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4543 `K <- (Al<=0.2, Ca<=1, ID<=9, Si<=0.5) [RHS<=0.7]` | #4545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4548 `K <- (Ca<=1, Mg<=0.9, Si<=0.1) [RHS<=0.7]` | #4640, #4704 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4705 `K <- (Ca<=0, Si<=0.3, Type<=0) [RHS<=0.7]` | #4556 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4560 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #4679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4562 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4660 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4565 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4607 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4585 `K <- (Ca<=0, Fe<=0, Si<=0.3) [RHS<=0.7]` | #4720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4589 `K <- (Al<=0.2, Ca<=1, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4637 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4674 `K <- (Al<=0.3, Ba<=0, Ca<=2, Si<=0.3) [RHS<=0.7]` | #4600 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4699 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4659 `K <- (Ba<=0, Ca<=2, ID<=6, Si<=0.8, Type<=0) [RHS<=0.7]` | #4621, #4712 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #4635 `K <- (Al<=0, Ca<=1, Si<=0.9, Type<=4) [RHS<=0.7]` | #4672, #4677 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4641 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #4643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4682 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #4698 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4687 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #4689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5235 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #4736, #4739, #4783, #4797, #4805, #4808, #4814, #4834, #4844, #4874, #4915, #4926, #4938, #4944, #5002, #5047, #5112, #5135, #5166, #5198, #5209, #5249, #5288, #5298, #5303, #5374, #5389, #5407, #5483, #5496 | condizione ridondante × 30 |
| RHS=K, soglia 0.6 | #4737 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #5497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4740 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #4815 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4741 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #4839, #4942, #5490 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5006 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4742 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5159 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4743, #5190, #5191, #5349 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4869 `K <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.3) [RHS<=0.6]` | #4744, #4775, #5285, #5369 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5086 `K <- (Ba<=0, ID<=9, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=0.6]` | #4745, #4748, #4749 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4746 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5091, #5103 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4751 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #4750, #5087, #5291, #5293, #5335 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #4752 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #5089 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4776 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #4753, #5090 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4974 `K <- (Al<=0.8, Ca<=4, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4754, #4756, #4764, #5101, #5102, #5105, #5118 | sbilanciata × 7 |
| RHS=K, soglia 0.6 | #4993 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4755, #4758, #4759, #4768, #4968, #5214 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #4757 `K <- (Al<=0.2, ID<=8, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4760, #4767, #4769, #4841, #4969 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4991 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4761, #4765, #4842, #4930, #4967, #4975, #4988, #5211, #5213 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4998 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4762, #5098, #5129, #5216, #5476 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4860 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #4763, #4795, #4802, #4813, #4877, #4923, #4937, #4943, #4986, #5017, #5078, #5113, #5165, #5167, #5199, #5280, #5290, #5299, #5355, #5383, #5394, #5409, #5493, #5498 | condizione ridondante × 24 |
| RHS=K, soglia 0.6 | #4766 `K <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #5055, #5100 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5056 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #4770, #4791, #5279 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5057 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #4771, #4792 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4772 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4820, #4824, #4951, #5393 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5239 `K <- (Ca<=1, Mg<=0.9, Na<=0) [RHS<=0.6]` | #4773, #4785, #4827, #4829, #4859, #4952, #4961, #5025, #5145, #5188, #5329, #5332, #5351, #5451, #5470 | condizione ridondante × 12; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4774 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #5148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4777 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #5339, #5340, #5417 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4879 `K <- (Ba<=0, ID<=5, Si<=0.1) [RHS<=0.6]` | #4778, #4999, #5218, #5338 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4779 `K <- (Ba<=0, ID<=3, Mg<=0.7, Si<=0.3) [RHS<=0.6]` | #5140, #5479 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4882 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #4781, #5000, #5016, #5276, #5390, #5488 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4782 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #4809, #4810, #4846, #4847, #4878, #4881, #4902, #4904, #4907, #4940, #4949, #4962, #5013, #5024, #5065, #5070, #5072, #5076, #5109, #5138, #5256, #5257, #5258, #5259, #5274, #5275, #5277, #5310, #5311, #5312, #5313, #5314, #5317, #5318, #5319, #5320, #5321, #5323, #5324, #5368, #5400, #5401, #5423, #5424, #5425, #5449, #5450, #5480 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 12 |
| RHS=K, soglia 0.6 | #4784 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #4826, #5073, #5169, #5170, #5207 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4786 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4798, #4872, #4896, #5079, #5243 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4787 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #4857, #4954, #5030, #5062, #5326 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #4789 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5262 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4794 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #5022, #5237 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4984 `K <- (Ca<=1, ID<=5, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #4799, #4800, #4965 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4801 `K <- (Ca<=1, ID<=3, Mg<=0.9, Na<=0.8) [RHS<=0.6]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4803 `K <- (Ca<=1, ID<=6, Mg<=0.9, Na<=0.1) [RHS<=0.6]` | #4804 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4908 `K <- (Al<=0.5, ID<=3, Mg<=0.9, Na<=0.4) [RHS<=0.6]` | #4806, #4995, #5123 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5403 `K <- (Al<=0.4, Ba<=0, Ca<=2, ID<=5) [RHS<=0.6]` | #4807, #4917, #4919, #4921, #5168, #5372 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5268 `K <- (Al<=0.9, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4811, #4886 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4816 `K <- (Al<=0, Ba<=1, Ca<=2, Na<=0.5, Type<=4) [RHS<=0.6]` | #4817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5357 `K <- (Al<=0, Mg<=0.9, Na<=0.5, Type<=4) [RHS<=0.6]` | #4818 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4947 `K <- (Al<=0.1, Ca<=1, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #4819, #4823, #4950, #5005 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4822 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #5004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4964 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #4825, #5499 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5034 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #4830, #4870, #4924 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4925 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.6) [RHS<=0.6]` | #4831, #5097, #5478 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4832 `K <- (Al<=0.6, Ba<=0, ID<=4, Na<=0.8) [RHS<=0.6]` | #4833, #5230, #5282, #5283, #5292, #5341 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4835 `K <- (Al<=0.9, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #4927, #5231, #5482 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4836 `K <- (Al<=0.2, Ba<=0, ID<=9, Na<=0.1) [RHS<=0.6]` | #5124 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4837 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #4909, #4936, #4970, #5116, #5126 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4840 `K <- (Al<=0.9, Ba<=0, ID<=1, Na<=0.8) [RHS<=0.6]` | #4871, #4913, #4928, #5284 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4843 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #4873, #4898, #4956, #5162, #5202, #5333, #5382, #5461 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4848 `K <- (Ca<=0, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #4867, #5252 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5240 `K <- (Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=0.6]` | #4849, #5448 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4851 `K <- (Ca<=1, Mg<=0, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #5358, #5443 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4854 `K <- (Ca<=1, Mg<=0, Na<=0.9, Si<=0.5) [RHS<=0.6]` | #5082 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5149 `K <- (Ba<=1, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4855, #5457 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4856 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #4889, #5041, #5269, #5359 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4858 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5367 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5080 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #4861, #5431 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4862 `K <- (Al<=0.9, Ca<=1, Mg<=0.1, Si<=0.9, Type<=0) [RHS<=0.6]` | #4864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4865 `K <- (Al<=0.9, Ca<=1, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #5360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4866 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.7, Type<=1) [RHS<=0.6]` | #5432 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4880 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #5266 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5157 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #4883, #4906, #5189 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4885 `K <- (Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=0) [RHS<=0.6]` | #5342 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5144 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #4887, #5174, #5204, #5206 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5322 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #4888, #4981, #5366 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4890 `K <- (Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #4903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5033 `K <- (Al<=0.5, Na<=0.9, Si<=0, Type<=3) [RHS<=0.6]` | #4891, #5377, #5378, #5380, #5420 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4892 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #5044, #5347 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5365 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #4893, #5039, #5040, #5061 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5141 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #4895, #5060, #5068, #5327, #5362, #5363 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5069 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #4901, #5059, #5254 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5071 `K <- (Ba<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4905, #5029 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4910 `K <- (Al<=0, ID<=9, Mg<=0.9, Na<=0.5) [RHS<=0.6]` | #4948, #5405 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4911 `K <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.2) [RHS<=0.6]` | #5484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4912 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #5095 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5035 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #4914 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4918 `K <- (Al<=0.4, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.6]` | #5370 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4929 `K <- (Ba<=0, Ca<=3, ID<=3, Na<=0.1) [RHS<=0.6]` | #5286 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4933 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #4935 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4939 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #5011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5161 `K <- (Ca<=0, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #4945, #5260, #5350, #5392 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4953 `K <- (Al<=0.2, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #5009, #5458 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5459 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4957, #4983, #5178, #5444, #5473 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4959 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #5028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4963 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #5194, #5406 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4987 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #4966, #5212, #5427 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5137 `K <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4971, #4972, #5119, #5120 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #4973 `K <- (Al<=0.8, Ca<=3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5023 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #4976 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5419 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #4977, #5253 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5460 `K <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #4978, #5433 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4982 `K <- (Al<=0.2, Mg<=0.9, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5356 `K <- (Ca<=1, ID<=5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4985, #5385 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #4989 `K <- (Ca<=1, ID<=3, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #5107 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4990 `K <- (Ca<=1, ID<=9, Na<=0, Si<=0.9) [RHS<=0.6]` | #4996, #5133, #5373, #5485 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5210 `K <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=0.6]` | #4992, #5110, #5201, #5248, #5308, #5414, #5494 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5134 `K <- (Al<=0.8, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4994, #5125, #5492 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #4997 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #5128, #5215, #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5295 `K <- (Al<=0.7, Ba<=0, Ca<=2, ID<=6, Na<=0.3) [RHS<=0.6]` | #5001, #5337 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5007 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #5184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5331 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #5008, #5255 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5063 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #5010, #5037, #5185, #5348 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5014 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #5388 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5018 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #5271, #5307 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5019 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #5304, #5305, #5306 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5173 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #5020, #5272 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5021 `K <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=0.6]` | #5236 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5027 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5032 `K <- (Al<=0.8, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0.6]` | #5232 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5328 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #5036, #5066, #5343, #5361, #5364 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #5195 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #5038, #5179, #5344, #5439 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5445 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5042, #5182, #5345, #5442 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5043 `K <- (Al<=0.3, Ca<=3, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #5346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5186 `K <- (Al<=0.5, Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #5045 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5064 `K <- (Al<=0.5, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #5046, #5187 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5051 `K <- (Al<=0.9, Ca<=1, ID<=9, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #5048, #5217, #5430 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5049 `K <- (Al<=0.9, Ca<=1, ID<=9, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #5050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5386 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #5052, #5053, #5054, #5384, #5387 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5075 `K <- (Ba<=1, Na<=0, Si<=0.5, Type<=0) [RHS<=0.6]` | #5325 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5453 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #5077 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5081 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #5193 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5084 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=0.9) [RHS<=0.6]` | #5395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5088 `K <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #5227, #5294, #5336 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5093 `K <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #5094, #5096 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5302 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #5106, #5114, #5115, #5117, #5289, #5413 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #5495 `K <- (Ca<=1, ID<=2, Na<=0.8) [RHS<=0.6]` | #5111 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5122 `K <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5242 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5486 `K <- (Ba<=1, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #5131, #5132, #5489 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5136 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #5491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5139 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #5265, #5481 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5142 `K <- (Ba<=0, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #5171, #5273 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5244 `K <- (Ba<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #5147, #5203, #5205 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5150 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5176, #5435 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5152 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5175, #5434 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5153 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #5180, #5437 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5154 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #5462, #5466 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5164 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #5208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5172 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #5270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5177 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5438 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5181 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #5440, #5441 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5465 `K <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #5192, #5446 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5225 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #5219, #5226, #5228 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #5220 `K <- (Al<=0.9, Ba<=0, ID<=8, Mg<=0.2, Na<=0.8) [RHS<=0.6]` | #5221, #5229 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5224 `K <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #5222, #5223 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5234 `K <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #5297 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5247 `K <- (Al<=0, Ca<=1, Mg<=0.9, Type<=3) [RHS<=0.6]` | #5391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5281 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #5251, #5396 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5261 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #5263 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #5353 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5300 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #5408 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5301 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #5404, #5410, #5412 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5316 `K <- (Al<=0, Ca<=1, Si<=0.9, Type<=3) [RHS<=0.6]` | #5315 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5330 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #5334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5411 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #5371 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5429 `K <- (Al<=0.7, Ca<=1, ID<=6, Mg<=0.4, Na<=0.9) [RHS<=0.6]` | #5426, #5428 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5463 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #5436 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5747 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #5500, #5546, #5547, #5590, #5597, #5633, #5706, #5732 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5501 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #5525, #5723 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5502 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #5559, #5592, #5608, #5724, #5741 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #5503 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #5504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5520 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #5505, #5506, #5507, #5508, #5512, #5515, #5517, #5518, #5524, #5526, #5527, #5528, #5530, #5531, #5534, #5538, #5539, #5540, #5541, #5542, #5545, #5548, #5549, #5550, #5551, #5553, #5554, #5555, #5556, #5560, #5562, #5564, #5570, #5572, #5573, #5574, #5578, #5586, #5587, #5588, #5589, #5594, #5595, #5598, #5599, #5601, #5602, #5604, #5605, #5607, #5609, #5611, #5612, #5613, #5614, #5617, #5618, #5619, #5622, #5631, #5636, #5637, #5638, #5645, #5653, #5658, #5664, #5671, #5675, #5690, #5695, #5709, #5714, #5726, #5727, #5728, #5736, #5743, #5744, #5749, #5750, #5751 | condizione ridondante × 74; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.5 | #5740 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5509, #5536, #5603, #5624, #5626, #5628, #5689, #5693, #5742 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5733 `K <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #5511, #5514, #5630, #5634, #5705, #5716 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5529 `K <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #5513, #5543, #5544, #5621, #5629, #5642, #5685, #5692, #5704, #5715, #5737 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #5516 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.5]` | #5571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5523 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #5581, #5652, #5669, #5677, #5698, #5702, #5720 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5533 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.3, Si<=0.8) [RHS<=0.5]` | #5575, #5648 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5535 `K <- (Al<=0.9, Ba<=0, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #5596, #5679 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5558 `K <- (Al<=0.2, Ba<=0, ID<=8, Na<=0.1) [RHS<=0.5]` | #5537, #5711 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5557 `K <- (Al<=0.6, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.5]` | #5600, #5707 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #5710 `K <- (Ba<=0, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5561, #5682 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #5566 `K <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5567 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #5697, #5721 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5568 `K <- (Ca<=2, Mg<=0.1, Na<=0, Si<=0.3) [RHS<=0.5]` | #5699, #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5569 `K <- (Ca<=2, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #5700, #5718 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #5593 `K <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.5) [RHS<=0.5]` | #5576, #5577, #5623, #5625, #5686, #5687, #5729, #5730, #5731, #5752, #5753 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #5748 `K <- (Ca<=0, ID<=6, Na<=0.2) [RHS<=0.5]` | #5610, #5627, #5641, #5646, #5654, #5659, #5663, #5666, #5673, #5688, #5694, #5725 | condizione ridondante × 12 |
| RHS=K, soglia 0.5 | #5616 `K <- (Ca<=2, Na<=0.3, Si<=0, Type<=0) [RHS<=0.5]` | #5635, #5644, #5650, #5668, #5708, #5713, #5717, #5735, #5745, #5746 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #5639 `K <- (Ca<=1, ID<=8, Na<=0, Si<=0.9) [RHS<=0.5]` | #5620, #5643, #5647, #5655, #5662, #5665, #5672, #5681, #5691, #5712, #5739 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #5640 `K <- (Ca<=1, ID<=6, Na<=0.1, Si<=0.8) [RHS<=0.5]` | #5738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5696 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #5674 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5754 `K <- (Al<=0.1, ID<=1, Na<=0.3) [RHS<=0.4]` | #5852, #5858, #5917 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #5755 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #5817, #5833, #5909 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #5756 `K <- (Al<=0, ID<=8, Na<=0.1) [RHS<=0.4]` | #5758, #5761, #5769, #5771, #5773, #5776, #5779, #5781, #5783, #5785, #5787, #5791, #5793, #5796, #5798, #5800, #5802, #5805, #5810, #5813, #5816, #5822, #5824, #5825, #5826, #5830, #5834, #5835, #5837, #5838, #5848, #5849, #5850, #5851, #5855, #5866, #5867, #5871, #5875, #5878, #5883, #5885, #5886, #5888, #5896, #5900, #5902, #5906, #5910, #5911, #5912, #5913, #5919, #5923, #5924, #5926, #5928 | condizione ridondante × 54; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #5757 `K <- (Al<=0.8, ID<=2, Na<=0) [RHS<=0.4]` | #5760, #5763, #5770, #5772, #5774, #5777, #5780, #5782, #5784, #5786, #5790, #5792, #5795, #5797, #5799, #5801, #5803, #5807, #5811, #5814, #5819, #5823, #5828, #5832, #5844, #5859, #5868, #5873, #5877, #5884, #5887, #5890, #5899, #5901, #5903, #5925, #5927 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #5759 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #5846 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5762 `K <- (Al<=0.1, Ba<=0, Mg<=0, Na<=0.2) [RHS<=0.4]` | #5841, #5842, #5860, #5861, #5862, #5863, #5864 | condizione ridondante × 7 |
| RHS=K, soglia 0.4 | #5821 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #5764, #5767 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #5921 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #5765, #5804, #5915 | condizione ridondante × 3 |
| RHS=K, soglia 0.4 | #5768 `K <- (Al<=0.8, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.4]` | #5820 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #5794 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #5914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5808 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #5893, #5897 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5857 `K <- (Ca<=2, ID<=5, Na<=0.3, Si<=0) [RHS<=0.4]` | #5829, #5879, #5880, #5916, #5920 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #5831 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #5918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #5872 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #5894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #6034 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #5929, #5931, #5932, #5933, #5935, #5940, #5942, #5943, #5944, #5947, #5949, #5950, #5951, #5953, #5958, #5959, #5961, #5962, #5963, #5964, #5965, #5966, #5967, #5968, #5969, #5970, #5972, #5973, #5975, #5976, #5977, #5984, #5985, #5987, #5988, #5990, #5992, #5993, #5998, #6000, #6002, #6003, #6009, #6010, #6011, #6013, #6014, #6017, #6023, #6025, #6026, #6027, #6031, #6032, #6033, #6042, #6044, #6045, #6046, #6048, #6050, #6051, #6057, #6058, #6059, #6060 | condizione ridondante × 66 |
| RHS=K, soglia 0.3 | #5930 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #5946, #5960, #5983 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #5936 `K <- (Al<=0.6, ID<=9, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.3]` | #5937, #5954, #6036 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #6055 `K <- (Al<=0.8, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #5938, #5939, #5955, #5956, #5989, #6012, #6035, #6037, #6043, #6047, #6053, #6054 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.3 | #5974 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #5978, #6004, #6015 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #5982 `K <- (Al<=0, ID<=4, Mg<=0.9, Na<=0.5) [RHS<=0.3]` | #5986, #5991, #6001, #6056 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #6061 `K <- (Al<=0, ID<=3, Na<=0.4) [RHS<=0.2]` | #6062, #6063, #6065, #6070, #6072, #6075, #6080, #6083, #6085, #6086, #6089, #6093, #6096, #6099, #6105, #6107, #6111, #6115, #6118, #6120, #6123, #6127, #6130, #6137, #6140, #6143, #6145, #6148, #6150, #6153, #6158, #6163, #6165, #6166, #6170, #6172, #6180, #6183, #6186, #6188, #6190, #6195, #6196, #6200, #6203, #6207, #6212, #6218, #6227, #6232, #6238, #6241, #6244, #6247, #6251, #6255, #6261, #6266, #6271, #6276, #6281, #6282, #6285, #6286 | condizione ridondante × 60; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.2 | #6064 `K <- (Al<=0.8, ID<=1, Na<=0) [RHS<=0.2]` | #6068, #6071, #6073, #6077, #6081, #6084, #6088, #6091, #6094, #6097, #6100, #6106, #6108, #6113, #6116, #6119, #6122, #6126, #6128, #6136, #6138, #6141, #6144, #6147, #6149, #6152, #6155, #6160, #6167, #6168, #6174, #6181, #6184, #6193, #6198, #6201, #6204, #6208, #6216, #6221, #6230, #6237, #6240, #6243, #6246, #6250, #6254, #6259, #6272, #6287 | condizione ridondante × 47; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #6090 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #6069, #6076, #6078, #6110, #6112, #6125, #6132, #6135, #6236 | condizione ridondante × 9 |
| RHS=K, soglia 0.2 | #6156 `K <- (Al<=0, ID<=6, Mg<=0.8, Na<=0.4) [RHS<=0.2]` | #6079, #6157, #6275 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #6092 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #6095, #6098, #6101, #6114, #6117, #6121, #6124, #6131, #6139, #6151, #6154, #6159, #6164, #6169, #6171, #6179, #6182, #6185, #6187, #6197, #6211, #6217, #6224, #6231, #6248, #6252, #6260, #6264, #6270, #6274, #6280, #6284 | a parità di distanza, si tiene la prima nell'ordine del file × 17; condizione ridondante × 15 |
| RHS=K, soglia 0.2 | #6225 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #6173, #6175 | condizione ridondante × 2 |
| RHS=K, soglia 0.2 | #6191 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #6199, #6202, #6206, #6209, #6215, #6220, #6229, #6233, #6239, #6242, #6245, #6249, #6253, #6256, #6262, #6268, #6273, #6278, #6283, #6288 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.2 | #6269 `K <- (Al<=0.4, ID<=5, Na<=0.3, Si<=0) [RHS<=0.2]` | #6277, #6279 | condizione ridondante × 2 |
| RHS=K, soglia 0.1 | #6289 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #6290, #6292, #6297, #6298, #6300, #6304, #6308, #6309, #6310, #6311, #6312, #6319, #6328, #6331, #6339, #6341, #6343, #6356, #6358, #6364, #6374, #6384, #6394, #6397, #6399, #6401 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.1 | #6388 `K <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0) [RHS<=0.1]` | #6314, #6317, #6318 | condizione ridondante × 3 |
| RHS=K, soglia 0.1 | #6327 `K <- (Ca<=2, ID<=1, Na<=0, Si<=0.7) [RHS<=0.1]` | #6333, #6340, #6342, #6344, #6357, #6370, #6378, #6383, #6393, #6398, #6400, #6402 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 5 |
| RHS=K, soglia 0 | #6405 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #6406, #6408, #6409, #6410, #6414, #6415, #6416, #6418, #6420, #6422, #6428, #6434, #6435, #6438, #6439, #6441, #6443, #6449, #6451, #6452, #6453, #6454, #6456, #6457 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #6459 `Ca <- (Type<=2) [RHS<=9]` | #6463, #6467, #6469 | condizione ridondante × 3 |
| RHS=Ca, soglia 8 | #6470 `Ca <- (Al<=0.4) [RHS<=8]` | #6483 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #6479 `Ca <- (Al<=0.9, Na<=0.9) [RHS<=8]` | #6474, #6477 | sbilanciata × 2 |
| RHS=Ca, soglia 8 | #6478 `Ca <- (Al<=0.9, Si<=0.9) [RHS<=8]` | #6480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6507 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #6484, #6485, #6486, #6487 | condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #6488 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.9) [RHS<=7]` | #6515, #6540 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #6492 `Ca <- (Mg<=0.9, Na<=0.6) [RHS<=7]` | #6516, #6530 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6522 `Ca <- (K<=0.9, Na<=0) [RHS<=7]` | #6494, #6533 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6495 `Ca <- (Al<=0.9, Ba<=1, Si<=0.5) [RHS<=7]` | #6499 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6496 `Ca <- (Al<=0.9, Ba<=0, Si<=0.9) [RHS<=7]` | #6497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6500 `Ca <- (ID<=5) [RHS<=7]` | #6506 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6503 `Ca <- (Al<=0.4, K<=0.3, Na<=0.9) [RHS<=7]` | #6504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6508 `Ca <- (Ba<=1, Si<=0.2) [RHS<=7]` | #6538 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6512 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #6509 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6527 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #6510 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #6517 `Ca <- (Al<=0.9, Si<=0.9, Type<=4) [RHS<=7]` | #6518 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6521 `Ca <- (Na<=0.5, Si<=0.9) [RHS<=7]` | #6528, #6541 | condizione ridondante × 2 |
| RHS=Ca, soglia 7 | #6523 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #6524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #6529 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #6531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6544 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.9) [RHS<=6]` | #6603 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6545 `Ca <- (Al<=0.8, Na<=0.9, Si<=0.5) [RHS<=6]` | #6601, #6631 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6546 `Ca <- (Al<=0.9, K<=0, Si<=0.9) [RHS<=6]` | #6563, #6575 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6620 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #6547 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6565 `Ca <- (Al<=0.2, Ba<=0, Si<=0.9) [RHS<=6]` | #6549, #6609, #6623 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6550 `Ca <- (Al<=0.7, K<=0.1, Si<=0.9) [RHS<=6]` | #6610, #6624 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6552 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #6551, #6556 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6553 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #6555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6634 `Ca <- (Na<=0.9, Si<=0.2, Type<=4) [RHS<=6]` | #6554, #6586 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6557 `Ca <- (Mg<=0.9, Na<=0.3) [RHS<=6]` | #6597 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6558 `Ca <- (ID<=9, K<=0.5, Si<=0.6) [RHS<=6]` | #6559, #6630 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6614 `Ca <- (K<=0.5, Na<=0.9, Si<=0.9) [RHS<=6]` | #6560, #6613 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6561 `Ca <- (Al<=0.5, Ba<=0, Na<=0) [RHS<=6]` | #6569, #6605 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #6574 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #6566, #6621 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6570 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #6568 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6591 `Ca <- (Mg<=0.9, Type<=2) [RHS<=6]` | #6576, #6590, #6592, #6598 | condizione ridondante × 4 |
| RHS=Ca, soglia 6 | #6578 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #6584, #6635 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #6580 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #6604 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #6585 `Ca <- (Ba<=0, Na<=0.6, Si<=0.9) [RHS<=6]` | #6607, #6615 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #6596 `Ca <- (Al<=0.9, Ba<=0, Na<=0.9, Si<=0.8) [RHS<=6]` | #6594, #6595, #6618 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #6632 `Ca <- (Na<=0.9, Si<=0.8, Type<=1) [RHS<=6]` | #6599, #6600, #6633 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #6608 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.9, Type<=4) [RHS<=6]` | #6617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #6628 `Ca <- (Al<=0.4, K<=0.4, Si<=0.9, Type<=4) [RHS<=6]` | #6611, #6612, #6627 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6695 `Ca <- (Al<=0, Na<=0.9, Type<=0) [RHS<=5]` | #6636, #6699, #6804 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #6637 `Ca <- (Al<=0.9, ID<=4, Na<=0.4) [RHS<=5]` | #6737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6800 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #6638, #6807 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6796 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #6639, #6740 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6799 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #6640, #6808 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6738 `Ca <- (ID<=9, K<=0.5, Na<=0.2) [RHS<=5]` | #6641, #6823 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6830 `Ca <- (Na<=0.8, Si<=0.1, Type<=4) [RHS<=5]` | #6644, #6673, #6763, #6789 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6708 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #6646 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6647 `Ca <- (Al<=0.4, Na<=0, Si<=0.9) [RHS<=5]` | #6686, #6694, #6769 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 5 | #6649 `Ca <- (Al<=0, Na<=0.9, Si<=0.9) [RHS<=5]` | #6770 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6709 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #6650, #6717 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6743 `Ca <- (Mg<=0.9, Na<=0.3, Type<=2) [RHS<=5]` | #6652, #6667, #6744, #6745 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6707 `Ca <- (K<=0.7, Mg<=0.9, Na<=0.9) [RHS<=5]` | #6653, #6654, #6760, #6801, #6826, #6827, #6828 | condizione ridondante × 7 |
| RHS=Ca, soglia 5 | #6735 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.9) [RHS<=5]` | #6655, #6716, #6829 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6657 `Ca <- (Mg<=0.9, Na<=0) [RHS<=5]` | #6710, #6712 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6658 `Ca <- (Al<=0.2, K<=0.9, Si<=0) [RHS<=5]` | #6661, #6662 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6659 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #6701, #6722 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #6664 `Ca <- (Mg<=0.9, Si<=0.9, Type<=1) [RHS<=5]` | #6671, #6750, #6783, #6785, #6802 | condizione ridondante × 5 |
| RHS=Ca, soglia 5 | #6731 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.5) [RHS<=5]` | #6665, #6778, #6781 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6666 `Ca <- (Mg<=0.9, Si<=0.2, Type<=4) [RHS<=5]` | #6777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6668 `Ca <- (ID<=9, K<=0.5, Si<=0.2) [RHS<=5]` | #6723, #6821 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6669 `Ca <- (ID<=9, K<=0.4, Si<=0.3) [RHS<=5]` | #6724 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6705 `Ca <- (ID<=9, K<=0.1) [RHS<=5]` | #6670, #6715, #6747 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6718 `Ca <- (Ba<=0, Na<=0.6, Si<=0.2) [RHS<=5]` | #6674, #6684, #6754, #6758, #6786 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6675 `Ca <- (Al<=0.5, K<=0.9, Na<=0.4, Si<=0.7) [RHS<=5]` | #6676, #6752 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6792 `Ca <- (K<=0.4, Na<=0.7, Si<=0.6) [RHS<=5]` | #6677, #6683 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6678 `Ca <- (Al<=0.4, K<=0.9, Na<=0.5, Si<=0.9) [RHS<=5]` | #6751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6679 `Ca <- (Al<=0.3, K<=0.9, Na<=0.9, Si<=0.9) [RHS<=5]` | #6680, #6681, #6755, #6756 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #6682 `Ca <- (Al<=0.5, K<=0.9, Na<=0.9, Si<=0.3) [RHS<=5]` | #6757, #6767 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6788 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #6685, #6825 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6733 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #6688, #6693 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6689 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #6690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6805 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #6692, #6728, #6816 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #6702 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #6812 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6703 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #6797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6704 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #6739, #6806 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6706 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.5) [RHS<=5]` | #6759 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6711 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #6787, #6832 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6719 `Ca <- (Ba<=0, Na<=0.1, Si<=0.7) [RHS<=5]` | #6779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6720 `Ca <- (Ba<=0, Na<=0.8, Si<=0.1) [RHS<=5]` | #6753 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #6721 `Ca <- (Ba<=0, Na<=0.4, Si<=0.4) [RHS<=5]` | #6793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6727 `Ca <- (Al<=0.3, ID<=9, Si<=0.6) [RHS<=5]` | #6725, #6726 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6732 `Ca <- (ID<=9, K<=0.9, Mg<=0.9) [RHS<=5]` | #6782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #6820 `Ca <- (ID<=8, Na<=0.4, Si<=0.9) [RHS<=5]` | #6746, #6819, #6822 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #6795 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.9) [RHS<=5]` | #6749, #6774 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6766 `Ca <- (Al<=0.4, Na<=0.9, Si<=0.7, Type<=1) [RHS<=5]` | #6761, #6765 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #6831 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #6764, #6768 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #6815 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #6811, #6813, #6814 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6936 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #6835, #6856, #6872, #6966 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6968 `Ca <- (K<=0.9, Na<=0.1, Si<=0.2) [RHS<=4]` | #6840, #6905, #7017 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #6843 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.3) [RHS<=4]` | #6853, #7002 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6938 `Ca <- (K<=0.8, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=4]` | #6846, #6848, #6857, #6859, #6860, #6885, #6886, #6919, #6933, #6939, #6961, #6963, #6985, #6987, #7009 | sbilanciata × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 4 | #6976 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.5, Type<=2) [RHS<=4]` | #6847, #6898, #6940, #6977, #7004 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6850 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #6983 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6906 `Ca <- (Al<=0.9, Mg<=0.9, Si<=0.1) [RHS<=4]` | #6852, #6878 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6893 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=4]` | #6854, #6934, #6956 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6858 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=4]` | #6962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6965 `Ca <- (K<=0.9, Na<=0.6, Si<=0.1) [RHS<=4]` | #6861, #6903, #6941, #6970 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6862 `Ca <- (Al<=0.1, K<=0.2, Na<=0.9, Si<=0.4) [RHS<=4]` | #6875, #6907 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6973 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #6864 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6943 `Ca <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.5) [RHS<=4]` | #6865 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7013 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #6866 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6920 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #6867, #6877 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6868 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #6910, #6911, #6914, #6946 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6869 `Ca <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=4]` | #6913, #6975 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6969 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #6870 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6873 `Ca <- (K<=0.4, Na<=0.9, Si<=0.3, Type<=0) [RHS<=4]` | #6909, #6912, #6992 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6874 `Ca <- (Al<=0.1, ID<=9, K<=0.9, Na<=0.3) [RHS<=4]` | #6881, #6929 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6876 `Ca <- (Al<=0, Ba<=0, Na<=0.9, Si<=0.5, Type<=3) [RHS<=4]` | #7011 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6879 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #6944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6880 `Ca <- (K<=0.3, Si<=0, Type<=0) [RHS<=4]` | #6999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6888 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #6902, #6971, #7014 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #6981 `Ca <- (Al<=0.1, ID<=7, K<=0.9, Si<=0.9) [RHS<=4]` | #6889, #6930 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6891 `Ca <- (K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=4]` | #6979 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6892 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=4]` | #6980 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7003 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=0.9) [RHS<=4]` | #6895 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6953 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.6, Type<=4) [RHS<=4]` | #6896, #6899 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #7005 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #6897, #7008 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #6904 `Ca <- (Ba<=2, Na<=0, Si<=0.5) [RHS<=4]` | #6967, #7016 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #6916 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #6908 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6915 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=4]` | #6952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6917 `Ca <- (ID<=9, Mg<=0.9, Si<=0.9) [RHS<=4]` | #6918 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6921 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #6923, #7012 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #6945 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #6922, #6964 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6925 `Ca <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=4]` | #6937 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6931 `Ca <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=4]` | #7007 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6942 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #7010 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7020 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #6948, #6951 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #6954 `Ca <- (Al<=0.5, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=4]` | #6990 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6955 `Ca <- (Al<=0.4, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=4]` | #6991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6995 `Ca <- (Al<=0.1, Na<=0) [RHS<=4]` | #6957 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #7018 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #6974 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #6978 `Ca <- (Mg<=0.9, Na<=0.9, Si<=0.2, Type<=4) [RHS<=4]` | #6986, #7000 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #6982 `Ca <- (Al<=0.2, ID<=9, K<=0.3, Si<=0.9) [RHS<=4]` | #6997 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7021 `Ca <- (Al<=0, ID<=9, Na<=0.9) [RHS<=3]` | #7192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7022 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Na<=0.3) [RHS<=3]` | #7024, #7027, #7316 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7439 `Ca <- (Al<=0.9, K<=0.9, Mg<=0.3, Na<=0.2) [RHS<=3]` | #7025, #7031, #7064, #7071, #7228, #7231, #7322, #7388, #7468 | sbilanciata × 7; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7441 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.9, Na<=0.2) [RHS<=3]` | #7026, #7029, #7315 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7161 `Ca <- (K<=0.9, Mg<=0.9, Na<=0) [RHS<=3]` | #7028, #7277, #7335, #7378 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7030 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.3) [RHS<=3]` | #7465 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7032 `Ca <- (Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7090 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7035 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #7054, #7461 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7040 `Ca <- (Al<=0.6, Mg<=0.9, Na<=0) [RHS<=3]` | #7213, #7331, #7422 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #7070, #7160, #7274, #7324, #7376 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7271 `Ca <- (Mg<=0.2, Na<=0.1, Type<=4) [RHS<=3]` | #7042, #7162, #7275, #7336, #7380, #7423, #7471 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7411 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #7045, #7046, #7298 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7410 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #7047, #7170, #7187, #7280, #7281, #7283, #7473 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #7368 `Ca <- (Al<=0.7, K<=0.8, Mg<=0.9, Si<=0.3) [RHS<=3]` | #7048, #7078, #7163, #7176, #7252, #7412 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7049 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Si<=0.9, Type<=3) [RHS<=3]` | #7172 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7050 `Ca <- (ID<=2, K<=0.3, Si<=0.9) [RHS<=3]` | #7055, #7193, #7261, #7295, #7396 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7051 `Ca <- (ID<=3, K<=0.3, Si<=0.8) [RHS<=3]` | #7052, #7118, #7270, #7405, #7407 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7053 `Ca <- (ID<=4, K<=0.9, Si<=0.2) [RHS<=3]` | #7382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7056 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #7058, #7294, #7385, #7404 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7057 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #7265, #7395 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7059 `Ca <- (ID<=3, K<=0.9, Si<=0.3) [RHS<=3]` | #7125, #7292, #7383 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7060 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #7122, #7269, #7287 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7140 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #7061, #7445 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7062 `Ca <- (Mg<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7326, #7375 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7063 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #7196, #7199, #7341, #7377, #7419, #7426, #7427 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7240 `Ca <- (ID<=9, Mg<=0.7, Si<=0.9) [RHS<=3]` | #7065, #7142, #7235, #7273 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #7066 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=3]` | #7311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7165 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #7067, #7164, #7472 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7253 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.7, Si<=0.9) [RHS<=3]` | #7068, #7094, #7095, #7167, #7171, #7173, #7174, #7175, #7194, #7254, #7255, #7264, #7278, #7409 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7069 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.7, Na<=0.2, Si<=0.7) [RHS<=3]` | #7072 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7470 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #7074 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7075 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.8) [RHS<=3]` | #7178, #7279, #7285 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7367 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.2, Si<=0.3) [RHS<=3]` | #7076, #7079, #7082 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7365 `Ca <- (Al<=0.1, K<=0.5, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7077, #7081, #7127, #7169, #7360, #7476 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #7369 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=3]` | #7080, #7183, #7300 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7083 `Ca <- (Al<=0.1, Ba<=2, Mg<=0.9, Si<=0.7) [RHS<=3]` | #7371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7374 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #7089 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7157 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Si<=0.5) [RHS<=3]` | #7092 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7420 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Si<=0.9) [RHS<=3]` | #7093, #7168, #7359, #7479 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7483 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #7096 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7097 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #7145, #7215 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7098 `Ca <- (K<=0, Na<=0.9, Si<=0.9, Type<=0) [RHS<=3]` | #7135, #7137, #7212, #7447 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7099 `Ca <- (K<=0.9, Na<=0.5, Si<=0, Type<=2) [RHS<=3]` | #7110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7101 `Ca <- (K<=0.9, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #7100, #7392 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7102 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #7216, #7217 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7111 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #7104, #7112, #7207, #7222, #7224, #7225, #7351 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7105 `Ca <- (K<=0.2, Na<=0.3, Si<=0.9, Type<=0) [RHS<=3]` | #7133, #7209, #7327 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7106 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #7342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7107 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #7108, #7208, #7210, #7211, #7218, #7362 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7109 `Ca <- (K<=0.9, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #7143, #7394 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7113 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #7223, #7350 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7114 `Ca <- (Al<=0.9, ID<=9, K<=0, Na<=0.9) [RHS<=3]` | #7286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7259 `Ca <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=3]` | #7116 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7456 `Ca <- (Al<=0.1, ID<=9, Na<=0.9, Si<=0.7) [RHS<=3]` | #7117, #7238, #7398, #7399 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #7288 `Ca <- (ID<=9, K<=0.2, Na<=0.8, Si<=0.9) [RHS<=3]` | #7119, #7237, #7289, #7290, #7291, #7386 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #7124 `Ca <- (ID<=9, Na<=0.5, Si<=0.3, Type<=0) [RHS<=3]` | #7293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7229 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.7, Type<=2) [RHS<=3]` | #7126, #7256, #7321, #7413, #7433 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7129 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #7429 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7130 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #7141, #7349, #7361, #7370 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7134 `Ca <- (Al<=0.6, K<=0.1, Na<=0.5, Type<=0) [RHS<=3]` | #7332 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7200 `Ca <- (Al<=0, Mg<=0.9, Si<=0.8) [RHS<=3]` | #7136 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7348 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.6, Type<=0) [RHS<=3]` | #7138, #7203, #7204, #7450 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7201 `Ca <- (Al<=0.3, K<=0.9, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7144, #7219 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7147 `Ca <- (Al<=0.3, Ba<=0, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #7146, #7202 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7343 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #7148 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7149 `Ca <- (Al<=0, Ba<=0, Na<=0.9, Si<=0.5, Type<=1) [RHS<=3]` | #7481 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7150 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #7220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7151 `Ca <- (Al<=0.2, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #7221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7402 `Ca <- (Al<=0.1, ID<=7, K<=0.9, Si<=0.7) [RHS<=3]` | #7155, #7266 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7158 `Ca <- (Al<=0.9, Ba<=0, ID<=8, Si<=0.2) [RHS<=3]` | #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7432 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7166, #7314 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7408 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=3]` | #7177, #7297, #7299, #7474, #7475 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7179 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.6, Si<=0.6, Type<=5) [RHS<=3]` | #7282, #7284 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7464 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=3]` | #7180, #7186 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7462 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=3]` | #7181 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7364 `Ca <- (Al<=0.9, K<=0.9, Mg<=0.9, Si<=0.1) [RHS<=3]` | #7182, #7185, #7303 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7191 `Ca <- (Al<=0.2, ID<=3, Si<=0.5) [RHS<=3]` | #7397 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7195 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #7363 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7197 `Ca <- (Al<=0.9, Mg<=0.2, Si<=0) [RHS<=3]` | #7354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7345 `Ca <- (Al<=0.2, Na<=0.9, Si<=0.5, Type<=0) [RHS<=3]` | #7205, #7206, #7451 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7301 `Ca <- (K<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=3]` | #7214, #7478 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7226 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.9, Type<=1) [RHS<=3]` | #7248, #7249, #7250, #7317, #7318, #7319 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #7227 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.9, Type<=2) [RHS<=3]` | #7241, #7296 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7230 `Ca <- (K<=0.2, Mg<=0.2, Na<=0.9, Type<=4) [RHS<=3]` | #7302, #7415, #7435, #7437, #7477 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7232 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #7245 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7438 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7233, #7320, #7416, #7440, #7442 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7234 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7239 `Ca <- (ID<=7, Mg<=0.9, Si<=0.9) [RHS<=3]` | #7236 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7434 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.6, Na<=0.8) [RHS<=3]` | #7242, #7305, #7309, #7312, #7313, #7414, #7436 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #7246 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.5, Na<=0.9, Type<=1) [RHS<=3]` | #7243, #7247, #7307, #7310 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #7431 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.6, Na<=0.9) [RHS<=3]` | #7244, #7308 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #7304 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=0.7, Type<=2) [RHS<=3]` | #7251, #7306, #7323 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #7257 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=3]` | #7480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7406 `Ca <- (Al<=0.5, ID<=9, K<=0.9, Si<=0.3) [RHS<=3]` | #7267, #7401 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7268 `Ca <- (Al<=0.2, ID<=9, Si<=0.5, Type<=0) [RHS<=3]` | #7400, #7403 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7325 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #7329, #7330 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #7333 `Ca <- (Al<=0.8, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=3]` | #7334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7485 `Ca <- (Na<=0.2, Si<=0.3, Type<=0) [RHS<=3]` | #7338 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7339 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #7393 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7340 `Ca <- (Al<=0.2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #7418 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7357 `Ca <- (Al<=0.5, Mg<=0.9, Si<=0, Type<=5) [RHS<=3]` | #7358, #7381 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #7387 `Ca <- (Ba<=0, K<=0.2, Mg<=0.9, Na<=0.4) [RHS<=3]` | #7443 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7389 `Ca <- (Ba<=0, K<=0.1, Mg<=0.9, Na<=0.6) [RHS<=3]` | #7444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7424 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.9) [RHS<=3]` | #7417, #7425 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7448 `Ca <- (Al<=0.7, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #7449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7458 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #7454 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #7463 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #7469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #7486 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #7487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7489 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #7696 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7490 `Ca <- (Al<=0, ID<=4, Na<=0.9) [RHS<=2]` | #7515, #7642, #7884, #8033, #8034, #8035, #8098, #8293, #8294 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7491 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #7598, #7667, #8030, #8099, #8238, #8242, #8244 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7494 `Ca <- (Al<=0.1, ID<=2, Na<=0.9) [RHS<=2]` | #8037 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7495 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.2) [RHS<=2]` | #7496 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7910 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #7497 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7862 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.3, Na<=0.3) [RHS<=2]` | #7499, #7785, #8056, #8124 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7500 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7851, #8193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7915 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #7501, #7636, #7731, #7831, #7853, #7903, #7919, #8059, #8198, #8283, #8288, #8290 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7503 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.1) [RHS<=2]` | #7860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7848 `Ca <- (Al<=0.8, K<=0.9, Mg<=0.1, Na<=0.2) [RHS<=2]` | #7504, #7576, #7789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7505 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.3, Na<=0) [RHS<=2]` | #7526, #7579, #7678, #7905, #7971 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #7917 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #7506, #7783, #7784, #7825, #7830, #7857, #7861, #7865, #8058, #8135, #8195, #8201 | condizione ridondante × 12 |
| RHS=Ca, soglia 2 | #7507 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #7511, #7992 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8171 `Ca <- (ID<=9, K<=0.1, Na<=0.9, Si<=0.3) [RHS<=2]` | #7508, #7514, #7516, #7661, #7663, #8061, #8248 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7928 `Ca <- (ID<=9, K<=0.3, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7509, #7645, #7651, #7832, #7931, #7932, #8089, #8092, #8093, #8095, #8147 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #7510 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=2]` | #7599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8060 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #7512, #7668, #7753, #8176, #8241 | condizione ridondante × 2; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8036 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=0.9) [RHS<=2]` | #7513, #7646, #8233, #8247 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7518 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #8228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7519 `Ca <- (Ba<=1, ID<=9, Mg<=0, Si<=0.3) [RHS<=2]` | #7554, #7665, #8186 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8225 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Si<=0.3) [RHS<=2]` | #7523, #7659, #7838, #7841, #8224, #8230, #8255, #8257, #8305, #8306 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8226 `Ca <- (Al<=0.8, ID<=9, Mg<=0.7, Si<=0.1) [RHS<=2]` | #7525, #7662, #8307 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7936 `Ca <- (ID<=9, K<=0.3, Si<=0) [RHS<=2]` | #7528, #7530, #7620, #7819, #7821, #7847, #8016, #8048, #8065, #8144, #8178 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7818 `Ca <- (Fe<=0, ID<=9, K<=0.9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7529, #7743 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7617 `Ca <- (Al<=0.4, K<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=2]` | #7531, #7532 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8014 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #7533, #7634, #7658 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7534 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=2]` | #7591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8298 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7535 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8140 `Ca <- (ID<=1, K<=0.9, Na<=0.2) [RHS<=2]` | #7539 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7540 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #7626, #8001, #8009, #8010, #8042 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7542 `Ca <- (Al<=0, K<=0.9, Na<=0.2, Type<=0) [RHS<=2]` | #7543, #7560, #7563, #7631, #7703, #7814, #7869, #7982, #8076, #8216 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7544 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #7630 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7548 `Ca <- (Al<=0.1, K<=0.1, Na<=0, Type<=2) [RHS<=2]` | #7622 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7549 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #7801, #7918 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7555 `Ca <- (ID<=9, K<=0.9, Mg<=0, Si<=0.2) [RHS<=2]` | #7813 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7980 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=0.9) [RHS<=2]` | #7557, #7564 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7974 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.7, Si<=0.2) [RHS<=2]` | #7558 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7798 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #7559, #7561, #7578, #7624, #7712, #7732, #8080, #8138 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7807 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=2]` | #7562, #7570, #7603, #8078, #8314 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #8190 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #7566, #7700, #7716, #7773, #8114 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7568 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #8149, #8162 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8258 `Ca <- (Ba<=1, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #7571, #7572, #7583, #7724, #7770, #8215 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7893 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #7573, #7953 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8202 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1, Type<=5) [RHS<=2]` | #7575, #7733, #7791 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7904 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.9) [RHS<=2]` | #7577, #7602, #7605, #7694 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7752 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #7580, #7767 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7901 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #7581, #7585, #7958 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8112 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #7582, #7782, #8113, #8130, #8200 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7797 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #7584, #7715, #7799, #7812, #7896, #8017, #8072, #8219, #8289 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7898 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #7586, #7587, #7606, #7672, #7736, #7764, #7948 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7685 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7588, #7604, #7739, #7742, #7766 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7968 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.7, Na<=0.9, Si<=0.7) [RHS<=2]` | #7589, #7610, #7612, #7614, #7615, #7684, #7686, #7734, #7740, #7765, #7942, #7967, #7970, #8165, #8170 | sbilanciata × 9; condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #8032 `Ca <- (Al<=0.4, ID<=9, K<=0, Na<=0.9) [RHS<=2]` | #7590, #7756, #8246 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8177 `Ca <- (ID<=9, K<=0.9, Na<=0.4, Si<=0.2) [RHS<=2]` | #7592, #7846, #7872 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8175 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #7593, #7873 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8183 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #7594, #8184 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8173 `Ca <- (ID<=9, K<=0.1, Na<=0.6, Si<=0.9) [RHS<=2]` | #7595, #7596, #7597, #7601, #7754, #7755, #7820 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #8296 `Ca <- (Ba<=1, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #7600, #7877, #8180 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7959 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.7, Na<=0.3, Si<=0.9) [RHS<=2]` | #7607, #7608, #7609, #7679, #7680, #7681, #7682, #7690, #7763, #7960, #7961, #8167 | sbilanciata × 10; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7675 `Ca <- (Al<=0.9, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.8) [RHS<=2]` | #7611, #7673 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7900 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #7613, #7966, #7969 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7674 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7618, #8311 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8022 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #7619, #7623, #8045, #8046 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #7625 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #7628 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7811 `Ca <- (Al<=0.4, K<=0.4, Mg<=0.9, Si<=0) [RHS<=2]` | #7629, #7709, #7713, #7714, #8077, #8079, #8081 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7633 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #7638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7639 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #7780, #8115 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7640 `Ca <- (Al<=0.8, ID<=8, Mg<=0, Na<=0.9) [RHS<=2]` | #7641, #7837, #7988 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8142 `Ca <- (ID<=1, K<=0.3, Na<=0.9) [RHS<=2]` | #7643, #7836, #7891, #7927, #7986, #8106, #8235, #8254 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7644 `Ca <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.2) [RHS<=2]` | #7652, #7654, #7840, #7987, #7999, #8031, #8148 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7647 `Ca <- (Al<=0.3, ID<=9, Mg<=0.7, Na<=0.9) [RHS<=2]` | #8039, #8096, #8146 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7649 `Ca <- (Al<=0.1, ID<=9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #8038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7933 `Ca <- (ID<=7, K<=0.4, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7650, #8091, #8094 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7669 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #7656 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8003 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #7657, #8004 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7660 `Ca <- (Al<=0.8, ID<=2, K<=0.9, Mg<=0.9, Si<=0.4) [RHS<=2]` | #8321 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8105 `Ca <- (Al<=0.1, ID<=3, Si<=0.9) [RHS<=2]` | #7666, #7886, #8240 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8064 `Ca <- (K<=0, Si<=0.3, Type<=0) [RHS<=2]` | #7670 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7894 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #7671 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7676 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7738 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7677 `Ca <- (Al<=0.7, K<=0.5, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #7688, #7689, #7735, #7759, #8027, #8158, #8308 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7683 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=2]` | #7706, #7719, #8073, #8150 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7687 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.9, Na<=0.4, Si<=0.7) [RHS<=2]` | #7692, #7693, #7695, #7741, #7768, #7769 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7859 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #7691, #7826, #7854, #8267 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8188 `Ca <- (Al<=0.6, Mg<=0, Na<=0.7, Type<=0) [RHS<=2]` | #7699 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7701 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.9, Si<=0.9, Type<=0) [RHS<=2]` | #7705, #7749, #7750, #7751, #7760, #7761, #7762 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8192 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #7702, #7718 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8217 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #7704, #7708, #8029, #8087, #8315 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7899 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #7707, #7725 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7810 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7711, #7975, #8282 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8279 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #7720, #8151 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7722 `Ca <- (Al<=0.7, Mg<=0.7, Na<=0.5, Si<=0.3, Type<=0) [RHS<=2]` | #7721, #7723 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8291 `Ca <- (Al<=0.6, Mg<=0.7, Na<=0.1, Si<=0.3) [RHS<=2]` | #7726, #8284 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8139 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.1, Si<=0.1) [RHS<=2]` | #7729, #7895, #8274 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7833 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #7744, #7817 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7835 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.4) [RHS<=2]` | #7746, #7748, #7985 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #8102 `Ca <- (Al<=0.5, ID<=9, Si<=0) [RHS<=2]` | #7757 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8260 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.3, Type<=0) [RHS<=2]` | #7771, #7923, #7924, #8220, #8222, #8318, #8319 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7772 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.7, Type<=1) [RHS<=2]` | #7940, #8161 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8191 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.9, Type<=0) [RHS<=2]` | #7774, #8117, #8127, #8128, #8137 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7775 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.7, Type<=1) [RHS<=2]` | #7776, #7778, #8052, #8053 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #7852 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7777, #7779, #8153, #8264 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #8111 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #7781, #8129, #8136 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7863 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=2]` | #7786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7787 `Ca <- (Al<=0.4, Ba<=1, Mg<=0, Na<=0.9, Type<=4) [RHS<=2]` | #7938, #7963 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8196 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #7788, #7965, #8278 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7866 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.6) [RHS<=2]` | #7790, #8125, #8204, #8205, #8207, #8263, #8265 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #7796 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #7800 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7805 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #7981, #8156 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7806 `Ca <- (Al<=0.3, K<=0.2, Mg<=0.9, Si<=0.2) [RHS<=2]` | #7809, #8160 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7827 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8051, #8121, #8123, #8206, #8266 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #7858 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #7828, #8050, #8054, #8120, #8270 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7829 `Ca <- (Ba<=0, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #7850, #8210 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7989 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=2]` | #7839, #7993, #7995, #7997 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #8141 `Ca <- (ID<=9, K<=0.1, Na<=0.1) [RHS<=2]` | #7842, #7844 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7878 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #7845, #8297 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7849 `Ca <- (Al<=0.9, K<=0, Mg<=0.3, Na<=0.6) [RHS<=2]` | #8268 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7855 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #7856, #7864, #8055, #8057, #8118, #8122, #8126, #8131 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7868 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #8023, #8316, #8317 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8100 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #7880, #8174, #8239 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7882 `Ca <- (Al<=0.8, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #8301 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8143 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #7888, #8185, #8300 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #7890 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #8302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7892 `Ca <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=2]` | #7944, #7954 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #7897 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #8011, #8021, #8085, #8223, #8280, #8281, #8312 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8069 `Ca <- (Ba<=0, ID<=9, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #7908, #8068, #8070, #8071 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7911 `Ca <- (Al<=0, Mg<=0.2, Na<=0.9) [RHS<=2]` | #7914, #7977 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7912 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #8277 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8008 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0) [RHS<=2]` | #7920, #8259 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7983 `Ca <- (Al<=0.9, Ba<=0, Mg<=0, Si<=0.2) [RHS<=2]` | #7921 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7979 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.9, Si<=0) [RHS<=2]` | #7925, #8236 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7929 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=0.9) [RHS<=2]` | #7926, #8090 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7934 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.3) [RHS<=2]` | #8145 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7937 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.4, Si<=0.9) [RHS<=2]` | #7956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7939 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #7957, #8086, #8320 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #7943 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #7950, #7972 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #7951 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #7945, #7973 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #8273 `Ca <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.6) [RHS<=2]` | #7946 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #7947 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #7962 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7955 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #8159 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8275 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #7964, #8276 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #7978 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #8272 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7984 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #8295 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7990 `Ca <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.1, Na<=0.8) [RHS<=2]` | #7991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #7996 `Ca <- (Al<=0.7, Ba<=0, ID<=6, Mg<=0.9, Na<=0.9) [RHS<=2]` | #7998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8024 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.9, Si<=0.7, Type<=3) [RHS<=2]` | #8026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8309 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #8028, #8082 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8182 `Ca <- (ID<=3, K<=0.1, Na<=0.9, Si<=0.9) [RHS<=2]` | #8040, #8256 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8062 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #8253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8074 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #8083, #8084, #8313 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8104 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #8088, #8116 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #8110 `Ca <- (K<=0.4, Mg<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #8107, #8132 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #8109 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #8108, #8119, #8133, #8134 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8152 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #8169 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8154 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=4) [RHS<=2]` | #8166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8157 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.1, Type<=4) [RHS<=2]` | #8163 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8189 `Ca <- (Al<=0, Mg<=0.9, Na<=0.9, Type<=0) [RHS<=2]` | #8285 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8271 `Ca <- (Al<=0.5, Ba<=1, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=2]` | #8203, #8208, #8209, #8262 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #8232 `Ca <- (Al<=0.2, ID<=9, Mg<=0.7, Si<=0.4) [RHS<=2]` | #8227, #8234, #8249 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #8229 `Ca <- (Al<=0.5, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=2]` | #8252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8231 `Ca <- (Al<=0.5, ID<=9, Mg<=0.9, Si<=0.1) [RHS<=2]` | #8250 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8243 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=0.9) [RHS<=2]` | #8245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #8286 `Ca <- (Al<=0.5, Mg<=0.9, Na<=0.4, Si<=0) [RHS<=2]` | #8287 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8325 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #8491, #8492, #9116, #9340 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8326 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #9151 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8328 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #9129 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8329 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #8473, #8589, #8942, #8947, #9055, #9111, #9466 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #8330 `Ca <- (Al<=0.4, ID<=5, Mg<=0.9, Na<=0.3, Si<=0.5) [RHS<=1]` | #8335, #8452 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8332 `Ca <- (Al<=0.4, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #8331, #8356, #8362, #8453 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8609 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8333, #8455, #8597, #8619, #9021, #9295 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9380 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.6) [RHS<=1]` | #8334, #8363, #8499, #8607 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9392 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.2) [RHS<=1]` | #8336, #8595, #8687, #9018 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8347 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #8337, #8338, #8456, #8459, #8596, #9019 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9072 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #8339, #8355, #8507, #8978, #8985, #9027 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8608 `Ca <- (Al<=0, ID<=9, Mg<=0.6, Na<=0.5) [RHS<=1]` | #8340, #8365, #8432, #8514, #8516, #8612, #8613, #9046, #9066, #9067, #9379, #9395 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #9389 `Ca <- (Al<=0.3, ID<=9, K<=0.1, Si<=0.1) [RHS<=1]` | #8341, #8349, #8350, #8376, #8416, #8460, #8703, #8706, #8992, #9020, #9024 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #8342 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #8592, #9013 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8983 `Ca <- (ID<=9, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #8344, #8346, #8348, #8352, #8358, #8360, #8361, #8604, #9028, #9041, #9042, #9043 | sbilanciata × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8616 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #8345, #9015, #9296 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9025 `Ca <- (Ba<=1, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #8351, #8354, #8454, #8458, #8598 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9384 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #8364, #8513 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8366 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #8470, #8614, #8707, #9108, #9452 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8367 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #8378, #8478, #9034, #9173, #9362 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8370 `Ca <- (Ba<=0, ID<=7, Mg<=0, Si<=0.2) [RHS<=1]` | #8408, #9148, #9226, #9337, #9344, #9363 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #8386 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=1]` | #8374, #8381, #8404, #8405, #8417, #8419, #8422, #9022 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8375 `Ca <- (Al<=0.1, Ba<=0, ID<=9, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8678 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8377 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8415, #8667, #8685, #9040 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8380 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.9, Si<=0.4) [RHS<=1]` | #9170 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9382 `Ca <- (Al<=0.8, ID<=1, K<=0.3, Si<=0.9) [RHS<=1]` | #8382, #8433, #8522, #8523, #8524, #8525, #8621, #8680, #9007, #9029, #9095, #9107, #9172, #9231, #9240, #9265, #9278, #9321, #9373, #9394, #9397 | condizione ridondante × 14; sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8383 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #8414, #9039 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8385 `Ca <- (Al<=0.5, Ba<=0, ID<=9, Mg<=0.1, Si<=0.3) [RHS<=1]` | #8413, #8421, #9026 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9102 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.9) [RHS<=1]` | #8387, #8980, #9261 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8389 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=0.9, Type<=0) [RHS<=1]` | #8388, #9260 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9100 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8390, #9106 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8682 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | #8392, #9256 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8972 `Ca <- (Fe<=0, ID<=1, K<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8393, #8970, #8971, #8975, #9084, #9085, #9451 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9038 `Ca <- (Ba<=0, ID<=6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #8394, #8599, #8601, #9368 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8984 `Ca <- (ID<=9, K<=0.4, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #8395, #8593, #8643, #8645, #8647, #8653, #8986 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9014 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.9, Si<=0.5) [RHS<=1]` | #8396, #8406, #8409, #9036 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9037 `Ca <- (Ba<=0, ID<=6, Mg<=0.9, Na<=0.2, Si<=0.6) [RHS<=1]` | #8398, #8400, #8407, #8509, #8518 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8399 `Ca <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9, Na<=0.4, Si<=0.4) [RHS<=1]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9032 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8401, #8410 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8508 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #8402, #8457, #8650, #8989, #9012, #9033 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9096 `Ca <- (ID<=2, K<=0.9, Mg<=0.2, Na<=0.5) [RHS<=1]` | #8403, #9175, #9178, #9372 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #9177 `Ca <- (Al<=0.6, Ba<=0, ID<=3, Mg<=0.2, Na<=0.5) [RHS<=1]` | #8412, #9031, #9044, #9179, #9228 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9168 `Ca <- (Al<=0.2, Ba<=0, ID<=9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8418, #8420 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8572 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #8424, #8723, #8807 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8557 `Ca <- (Ba<=0, K<=0, Mg<=0.9, Na<=0.3, Si<=0.6) [RHS<=1]` | #8425 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9181 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #8426, #8584, #8631 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8462 `Ca <- (Al<=0, K<=0, Na<=0.3, Type<=0) [RHS<=1]` | #8427, #8567, #8578, #9053 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8717 `Ca <- (Al<=0.9, K<=0, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #8428 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9061 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #8429, #8494, #9062 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9242 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #8431, #8511, #9045, #9393 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8434 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #8611, #9324 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8435 `Ca <- (Ba<=1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #9098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9077 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #8437, #8517 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8615 `Ca <- (Al<=0.8, ID<=3, Mg<=0.4, Na<=0.1) [RHS<=1]` | #8438, #8498, #9101, #9176 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8440 `Ca <- (ID<=6, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8648 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9004 `Ca <- (ID<=7, K<=0.2, Mg<=0.9, Na<=0.6, Si<=0.9) [RHS<=1]` | #8441, #8442, #8447, #8979, #8997, #9003, #9088 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9094 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8443, #8977 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8627 `Ca <- (ID<=9, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8444, #8445, #8446, #8449, #8633, #8634, #8635, #8636, #8637, #8640, #8657, #8663, #8668, #8711, #9091 | condizione ridondante × 15 |
| RHS=Ca, soglia 1 | #9005 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #8448, #8638, #9089 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8465 `Ca <- (ID<=7, K<=0.9, Mg<=0, Si<=0.2) [RHS<=1]` | #8475, #8675 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8469 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #8699, #9343 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8474 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.9, Si<=0.8) [RHS<=1]` | #9203 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9287 `Ca <- (K<=0.3, Mg<=0.9, Na<=0.3, Si<=0) [RHS<=1]` | #8476, #8480, #8742, #8743, #8744, #8752, #8780, #8791, #9250 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #8479 `Ca <- (Al<=0.7, Ba<=1, K<=0, Mg<=0.8, Si<=0.2) [RHS<=1]` | #8573, #8719, #8727, #9206 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8956 `Ca <- (Al<=0, K<=0.4, Mg<=0.9, Si<=0.5) [RHS<=1]` | #8481, #8714, #8786, #8867, #9124, #9130, #9153, #9341, #9428 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9117 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #8482 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9132 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.8) [RHS<=1]` | #8483, #8862, #9131, #9155, #9208, #9218, #9307 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9114 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8485, #8754, #8760 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #8749 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8486, #8544 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8739 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #8487, #8488, #8735, #8736, #8894, #8896 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8964 `Ca <- (Al<=0.4, K<=0.1, Mg<=0.9, Si<=0) [RHS<=1]` | #8489, #8790, #8792, #8966, #9251, #9436, #9437, #9450, #9478 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #9115 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8490, #8817, #8822, #9125, #9133, #9134, #9143, #9219, #9247, #9306, #9467 | condizione ridondante × 11 |
| RHS=Ca, soglia 1 | #9386 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #8495, #9009, #9381 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8496 `Ca <- (Al<=0.3, ID<=9, K<=0, Na<=0.2, Si<=0.9) [RHS<=1]` | #8504, #8697, #8709, #9401, #9483 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #9068 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #8497, #9328, #9330, #9453 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8500 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #8502, #8520, #9010, #9264 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8501 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8521, #9263 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8503 `Ca <- (Al<=0.3, ID<=6, K<=0, Na<=0.4, Si<=0.9) [RHS<=1]` | #8506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9390 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #8510, #9396 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9374 `Ca <- (Al<=0.1, ID<=3, K<=0.9, Si<=0.9) [RHS<=1]` | #8512, #9237 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9059 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #8519 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8853 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #8526, #8527, #8530, #8804, #8815, #8820, #8830 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9161 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.7) [RHS<=1]` | #8528, #8809, #8821, #8839, #8855, #8864, #9123, #9302 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8816 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #8529, #8826, #8854, #8865 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9213 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Si<=0.3, Type<=2) [RHS<=1]` | #8531, #8831, #9214 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8532 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=0.9, Type<=1) [RHS<=1]` | #8533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8534 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.5, Na<=0.7, Si<=0.8, Type<=1) [RHS<=1]` | #8535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9211 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.9, Si<=0.8, Type<=3) [RHS<=1]` | #8536, #9212 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8856 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.8, Si<=0.6) [RHS<=1]` | #8537, #8539, #8852, #8858 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8841 `Ca <- (Al<=0.3, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.6) [RHS<=1]` | #8538, #8840 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8540 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=1) [RHS<=1]` | #8541, #8545 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8546 `Ca <- (Ba<=1, Mg<=0, Na<=0.1, Si<=0.5, Type<=0) [RHS<=1]` | #8798, #8911 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8548 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #8787 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8876 `Ca <- (K<=0.9, Mg<=0.9, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8549, #8908, #8909, #9244, #9309, #9310, #9460 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #8550 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #8789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8553 `Ca <- (Ba<=1, Mg<=0.9, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #8797, #8887, #8906, #8914, #8915, #9301, #9312 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9183 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #8556 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8558 `Ca <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #9407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9050 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #8559, #8712, #8726, #8775, #8842, #9160, #9350, #9411, #9412, #9423 | condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #9189 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #8577, #9288 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8961 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #8579, #8580, #8721, #8729, #9083, #9185, #9186, #9463 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9119 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0) [RHS<=1]` | #8583 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8948 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #8590 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9371 `Ca <- (Ba<=0, ID<=5, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8594 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9332 `Ca <- (Ba<=0, ID<=9, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #8600, #9339 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9370 `Ca <- (Ba<=0, ID<=9, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #8602, #8603, #9233, #9334, #9338 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #8617 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #9073, #9180, #9327, #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9103 `Ca <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.2) [RHS<=1]` | #8618, #9030, #9297 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8625 `Ca <- (ID<=7, K<=0.9, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #8623, #9002 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8993 `Ca <- (ID<=7, K<=0.2, Mg<=0.9, Na<=0.9, Si<=0.4) [RHS<=1]` | #8626, #8688, #8690, #8991 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #8628 `Ca <- (ID<=5, K<=0, Mg<=0.9, Si<=0.6, Type<=0) [RHS<=1]` | #8694 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8629 `Ca <- (ID<=3, K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9230 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #8630, #9320, #9377 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9254 `Ca <- (Al<=0.2, ID<=9, K<=0.9, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8639, #8669, #8670, #8672, #8674, #9090 | condizione ridondante × 6 |
| RHS=Ca, soglia 1 | #9000 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8641, #8655, #8656, #8661, #8665, #8698, #8981, #8996, #9008 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #8976 `Ca <- (ID<=7, K<=0.3, Mg<=0.9, Na<=0.4, Si<=0.9) [RHS<=1]` | #8644 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8988 `Ca <- (ID<=4, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.8) [RHS<=1]` | #8649, #8658 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8994 `Ca <- (ID<=5, K<=0.9, Mg<=0.1, Na<=0.9, Si<=0.6) [RHS<=1]` | #8652, #8701, #9484 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8995 `Ca <- (ID<=6, K<=0.9, Mg<=0, Na<=0.9, Si<=0.6) [RHS<=1]` | #8654, #8691, #9006 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8999 `Ca <- (ID<=7, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #8660 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8689 `Ca <- (Al<=0.3, ID<=9, K<=0.9, Mg<=0.7, Si<=0.3) [RHS<=1]` | #8662, #8666, #8671, #8673, #8704, #8705 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9104 `Ca <- (ID<=4, K<=0.3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #8664, #8692, #9001 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9093 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #8676, #8683, #8702, #9257 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8693 `Ca <- (Al<=0.8, ID<=4, K<=0.9, Mg<=0.2, Si<=0.2) [RHS<=1]` | #8700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9378 `Ca <- (Al<=0.3, ID<=9, K<=0, Si<=0.3) [RHS<=1]` | #8710 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8713 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #9207, #9209 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8960 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #8715, #8720, #8740, #8893, #8967, #9462 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8722 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #8782, #8814 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8724 `Ca <- (Al<=0.5, K<=0.1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #8863 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8725 `Ca <- (Al<=0.1, K<=0.9, Mg<=0.9, Na<=0.5, Si<=0.5) [RHS<=1]` | #8803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8731 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #8750 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8733 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #8732, #8895 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8734 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #8813, #9474 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8963 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #8737, #8741, #8746, #8753, #8897, #9470, #9471, #9473 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #8745 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #8823, #8832, #8850, #8851 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #8748 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.4) [RHS<=1]` | #8771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8765 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #8751, #8845, #9146 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8755 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #8811, #8812 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8761 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #8756, #9147 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8759 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.3, Si<=0.2) [RHS<=1]` | #9142, #9304 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9121 `Ca <- (Al<=0.4, Ba<=1, Mg<=0.2, Si<=0) [RHS<=1]` | #8763, #8802, #9442, #9444, #9448, #9449 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8768 `Ca <- (Al<=0.6, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #8764, #9150 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9120 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #8766 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8769 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #9140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8770 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #8861 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8776 `Ca <- (Al<=0.5, K<=0.9, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #9156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8779 `Ca <- (Al<=0.4, K<=0.9, Mg<=0.9, Na<=0.4, Si<=0.1) [RHS<=1]` | #9159 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9139 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #8785, #8837 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8805 `Ca <- (Al<=0.3, Ba<=1, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=1]` | #9204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8808 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #9205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8810 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.9, Na<=0.9, Si<=0.9) [RHS<=1]` | #8834, #8835 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8818 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=1]` | #8825, #8833, #8849, #8857 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #8819 `Ca <- (Al<=0.9, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.4) [RHS<=1]` | #8828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8824 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #8829 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8836 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0, Na<=0.9, Si<=0.8) [RHS<=1]` | #8843 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9138 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #8838 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9414 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #8844, #8848, #9424 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #8846 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=0.9, Si<=0.3) [RHS<=1]` | #9216 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8974 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #8868, #9166 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8869 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=1]` | #8892, #9167 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #8890 `Ca <- (K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.7, Type<=0) [RHS<=1]` | #8871, #8889, #8902, #8921, #8922, #8923, #8926, #8927, #8929 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8872 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #8920 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8938 `Ca <- (K<=0.2, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #8877, #8878, #8901, #8905, #8910, #8928, #8931, #9308, #9475, #9476, #9477, #9481 | condizione ridondante × 12 |
| RHS=Ca, soglia 1 | #8879 `Ca <- (K<=0.9, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #8883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9273 `Ca <- (K<=0.1, Mg<=0.9, Na<=0, Type<=0) [RHS<=1]` | #8882, #8885 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8886 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #8925 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8888 `Ca <- (K<=0.2, Mg<=0.9, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #8924 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9391 `Ca <- (Al<=0.7, ID<=2, K<=0.1, Si<=0.4) [RHS<=1]` | #8891, #8990, #9097, #9105, #9232, #9322, #9323 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #8903 `Ca <- (Al<=0.3, K<=0.9, Mg<=0.9, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #8898, #9303 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8899 `Ca <- (Al<=0.4, K<=0.3, Mg<=0, Na<=0.9, Si<=0.8, Type<=0) [RHS<=1]` | #8930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8904 `Ca <- (Al<=0.2, K<=0.9, Mg<=0.9, Na<=0.9, Si<=0.7, Type<=0) [RHS<=1]` | #8900, #9300 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #9434 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #8918, #9445 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9284 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.9, Type<=0) [RHS<=1]` | #8932 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9271 `Ca <- (K<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=1]` | #8933, #8934, #9210, #9346, #9480, #9482 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #8939 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.9, Type<=0) [RHS<=1]` | #9220, #9279, #9468 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #8940 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #8941, #9281, #9285, #9286 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #8945 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #9188 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #8958 `Ca <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #9356, #9461 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9268 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #9023, #9365, #9369 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9052 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #9057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9092 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #9229, #9318, #9376 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #9118 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #9249, #9421 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9427 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #9122 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9426 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #9137 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9145 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.2) [RHS<=1]` | #9305 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9164 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #9163, #9315 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9239 `Ca <- (Al<=0, Ba<=0, ID<=4, Si<=0.9) [RHS<=1]` | #9169, #9171, #9241, #9255, #9258, #9385 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #9246 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #9215 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9333 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.6, Si<=0.9) [RHS<=1]` | #9234, #9335, #9336, #9357, #9358, #9359, #9360, #9361, #9364 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #9243 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Si<=0.4) [RHS<=1]` | #9398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9248 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #9469 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9252 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #9253 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9272 `Ca <- (K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #9280, #9479 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9274 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #9283 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9387 `Ca <- (Al<=0.1, ID<=9, K<=0, Si<=0.9) [RHS<=1]` | #9298, #9299 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #9316 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.9, Na<=0.5, Si<=0.1, Type<=4) [RHS<=1]` | #9317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #9403 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #9347 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9405 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=0.9) [RHS<=1]` | #9348, #9404 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #9408 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #9349 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9419 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #9351 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #9406 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #9416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9683 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #9489, #9492, #9533, #9610, #9936 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #9598 `Ca <- (Al<=0, Ba<=0, ID<=2, Si<=0.3) [RHS<=0]` | #9491, #9494, #9514, #9515, #9526, #9527, #9528, #9538, #9546, #9555, #9572, #9573, #9612, #9616, #9702, #9727, #9729, #9779, #9953, #9987, #9993 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9493 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0]` | #9498 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9495 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #9541, #9552, #9761 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9497 `Ca <- (Al<=0.3, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #9509, #9532, #9918, #9949, #9967, #9973 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 0 | #9521 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9523 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #9542 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9531 `Ca <- (Al<=0.1, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9591, #9592, #9647, #9732 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9964 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #9548, #9551, #9556 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9562 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #9597, #9600, #9602, #9603, #9604, #9607, #9608, #9611, #9636, #9639, #9640, #9641, #9642, #9651, #9657, #9673, #9674, #9676, #9677, #9695, #9697, #9713, #9725, #9744, #9745, #9746, #9752, #9754, #9757, #9806, #9812, #9815, #9863, #9880, #9922, #9950, #9997, #9998 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9565 `Ca <- (ID<=1, K<=0.9, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9579, #9649, #9650, #9773 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9696 `Ca <- (Al<=0.4, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #9567, #9733, #9735, #9855, #9878, #9905 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9596 `Ca <- (Ba<=0, ID<=2, K<=0, Na<=0.5, Si<=0.5) [RHS<=0]` | #9618, #9638, #9660 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #9609 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #9622, #9678 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9620 `Ca <- (Al<=0.1, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4) [RHS<=0]` | #9755 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9663 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #9952 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #9684 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #9685, #9686, #9691, #9717, #9728, #9758, #9791, #9986, #9992 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #9814 `Ca <- (ID<=2, K<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #9701, #9916 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9756 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Mg<=0.1, Si<=0.7) [RHS<=0]` | #9703, #9856 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #9751 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #9704, #9705, #9753, #9765, #9805, #9886, #9999 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9760 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #9708, #9709, #9742 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #9711 `Ca <- (Al<=0.4, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #9712 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9720 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #9721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9767 `Ca <- (Al<=0.2, ID<=2, K<=0.5, Mg<=0.1, Si<=0.2) [RHS<=0]` | #9923, #9926 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9846 `Ca <- (Al<=0.2, K<=0, Mg<=0.2, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0]` | #9852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #9857 `Ca <- (Ba<=0, ID<=2, K<=0.4, Mg<=0.1, Na<=0.7, Si<=0.4) [RHS<=0]` | #9858, #9869 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #9917 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #9870, #9937 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #9898 `Ca <- (Al<=0.3, Ba<=0, ID<=9, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #9900 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #10009 `Ba <- (Type<=9) [RHS<=3]` | #10001, #10003, #10005, #10006, #10007 | sbilanciata × 5 |
| RHS=Ba, soglia 3 | #10002 `Ba <- (Na<=0.9) [RHS<=3]` | #10004 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10247 `Ba <- (ID<=9, Na<=0.9, Si<=0.9) [RHS<=2]` | #10010, #10064, #10066, #10160 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #10011 `Ba <- (Al<=0.2, Na<=0.9, Si<=0.1) [RHS<=2]` | #10030, #10040 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10187 `Ba <- (Mg<=0.9, Si<=0) [RHS<=2]` | #10012, #10080 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10241 `Ba <- (Al<=0.1, Na<=0.4) [RHS<=2]` | #10013, #10026 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10242 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #10014, #10027, #10031, #10041, #10063, #10103, #10120, #10182, #10198, #10222, #10225 | condizione ridondante × 11 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10032, #10069, #10181 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10153 `Ba <- (K<=0.9, Na<=0) [RHS<=2]` | #10016, #10109, #10231 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10223 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #10022, #10175, #10177, #10195, #10196, #10197, #10203, #10226 | condizione ridondante × 4; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #10023 `Ba <- (Al<=0.4, K<=0.5, Na<=0.6, Type<=4) [RHS<=2]` | #10045, #10046 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10028 `Ba <- (Al<=0.5, Si<=0.9, Type<=0) [RHS<=2]` | #10110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10033 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=2]` | #10212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10034, #10036, #10049, #10073, #10081, #10084, #10094, #10167, #10185, #10190, #10211, #10214, #10217, #10221 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10035, #10039, #10091, #10107, #10140 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #10037 `Ba <- (Ca<=0, Na<=0.6) [RHS<=2]` | #10112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10038 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #10129 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10131 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #10042, #10058, #10082, #10128, #10130 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10098 `Ba <- (Al<=0.3, K<=0.9, Si<=0.9, Type<=1) [RHS<=2]` | #10043, #10044 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10154 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #10047, #10144, #10157 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10246 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #10048, #10059, #10158, #10173, #10199, #10200, #10201, #10206, #10244 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10138 `Ba <- (K<=0.9, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #10050, #10101 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10230 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #10051, #10150, #10188, #10219 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10245 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #10052, #10141, #10151 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10116 `Ba <- (Al<=0.7, Mg<=0.9, Na<=0.1) [RHS<=2]` | #10053, #10143 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10070, #10086, #10126 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10056 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #10071, #10087, #10089, #10183 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10133 `Ba <- (Al<=0.4, K<=0.9, Na<=0.7, Si<=0.5) [RHS<=2]` | #10057, #10085 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10060 `Ba <- (Ca<=3, K<=0, Type<=2) [RHS<=2]` | #10096, #10179 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10165 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.9) [RHS<=2]` | #10061, #10062, #10095, #10119, #10124, #10146, #10147, #10168, #10176, #10213, #10248 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ba, soglia 2 | #10220 `Ba <- (K<=0.8, Mg<=0.9, Si<=0.2) [RHS<=2]` | #10067, #10068, #10113, #10149 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10078 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #10072, #10076, #10083, #10142, #10238 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10079 `Ba <- (K<=0.2, Na<=0.9, Si<=0.9) [RHS<=2]` | #10074, #10207, #10236 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10075 `Ba <- (K<=0.9, Na<=0.4, Si<=0.5) [RHS<=2]` | #10145, #10166, #10233 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10172 `Ba <- (Al<=0.2, Ca<=1, K<=0.7, Si<=0.9) [RHS<=2]` | #10088, #10100, #10125, #10171, #10186, #10209, #10227 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10090, #10097, #10189, #10192, #10193, #10249 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #10228 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #10092, #10210 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10216 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #10099, #10121 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10152 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #10102, #10136, #10137, #10139 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #10205 `Ba <- (Al<=0.1, K<=0.9, Na<=0.6) [RHS<=2]` | #10104 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10239 `Ba <- (Ca<=1, K<=0.7, Si<=0.1) [RHS<=2]` | #10105, #10106, #10180, #10184 | condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #10108 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10162 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #10111, #10218 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10117 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #10123, #10170, #10204 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10118, #10202 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10194 `Ba <- (Al<=0.9, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=2]` | #10122, #10208 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10127 `Ba <- (Al<=0.4, K<=0.9, Na<=0.9, Si<=0.2) [RHS<=2]` | #10132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10164 `Ba <- (ID<=9, K<=0.1, Mg<=0.9) [RHS<=2]` | #10191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10237 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10250 `Ba <- (Al<=0.8, ID<=8, Na<=0) [RHS<=1]` | #10251, #10574, #10679 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #10253 `Ba <- (Al<=0.1, ID<=3, Na<=0.9) [RHS<=1]` | #10325, #10460, #10520 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10607 `Ba <- (Ca<=1, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #10256, #10289, #10290, #10355, #10623 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10257, #10272, #10273, #10292, #10369 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10319 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #10258, #10553 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10259 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #10264, #10413 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10261 `Ba <- (Al<=0.8, Na<=0.1, Si<=0.1) [RHS<=1]` | #10415, #10675 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10266 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #10275, #10410, #10441, #10512, #10637 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10367 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.9) [RHS<=1]` | #10268, #10315, #10465, #10487, #10500, #10522, #10658 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10576 `Ba <- (ID<=9, K<=0.7, Na<=0.2) [RHS<=1]` | #10269, #10495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10270, #10280, #10372, #10518, #10562, #10567, #10685 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #10335 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #10271, #10286, #10299, #10320, #10346, #10349, #10350, #10352, #10353, #10396, #10397, #10398, #10399, #10402, #10403, #10417, #10419, #10421, #10423, #10429, #10431, #10434, #10437, #10483, #10515, #10526, #10535, #10537, #10539, #10541, #10570, #10584, #10585, #10599, #10608, #10615, #10628, #10648 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #10274 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #10307, #10598 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10276 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #10277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10528 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4, Type<=0) [RHS<=1]` | #10278, #10389, #10569 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10336 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #10279, #10309, #10597, #10629, #10630, #10632 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10663 `Ba <- (Ca<=2, Na<=0.4, Si<=0.3) [RHS<=1]` | #10282, #10294, #10473, #10612, #10659 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10297 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10284, #10293, #10304, #10306, #10344, #10391, #10400, #10401, #10404, #10427, #10440, #10472, #10503, #10509, #10543, #10609, #10611 | sbilanciata × 9; condizione ridondante × 8 |
| RHS=Ba, soglia 1 | #10481 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.1) [RHS<=1]` | #10285, #10330, #10426, #10605 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10664 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #10287, #10339, #10341 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10288 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #10393, #10444 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10321 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #10291, #10447, #10507, #10688 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10296 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #10295, #10432, #10504, #10506 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10298 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #10328, #10508 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10653 `Ba <- (Al<=0.7, ID<=9, K<=0.5, Si<=0.9) [RHS<=1]` | #10302, #10322, #10361, #10365, #10412, #10652, #10655 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10689 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10303, #10373, #10686 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #10511 `Ba <- (Al<=0.9, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #10305, #10329, #10334, #10618, #10660, #10661 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10308 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10527, #10561, #10606, #10622 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10555 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #10311, #10362, #10462, #10640, #10649, #10680 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10463 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #10312, #10323, #10363, #10428, #10466, #10474, #10502, #10546 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10556 `Ba <- (Al<=0.4, ID<=9, Si<=0.5) [RHS<=1]` | #10313, #10468, #10475 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10314 `Ba <- (Al<=0.8, ID<=4, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10366, #10457, #10458, #10459, #10464, #10650 | sbilanciata × 6 |
| RHS=Ba, soglia 1 | #10317 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #10529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10603 `Ba <- (Ca<=1, ID<=9, K<=0.1) [RHS<=1]` | #10324, #10453, #10456, #10579, #10656 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10683 `Ba <- (Ca<=2, ID<=4, Na<=0.4) [RHS<=1]` | #10326, #10461, #10575 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10484 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #10331, #10454, #10524, #10568 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10332 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #10333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10445, #10631 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10340 `Ba <- (Al<=0.8, Ca<=3, Na<=0.4, Si<=0.1) [RHS<=1]` | #10343, #10425 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10665 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #10342, #10354 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10345, #10442, #10532, #10581, #10626, #10644 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10513 `Ba <- (Al<=0.1, Ca<=0, Na<=0.9) [RHS<=1]` | #10347, #10348, #10370, #10395, #10416, #10418, #10420, #10422, #10424, #10430, #10433, #10436, #10497, #10534, #10536, #10538, #10540, #10542, #10566, #10592, #10600, #10613, #10627, #10643, #10645, #10668, #10669 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 1 | #10514 `Ba <- (Al<=0.5, Ca<=0, Na<=0.4) [RHS<=1]` | #10351, #10583, #10586, #10587, #10666 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10636 `Ba <- (Al<=0.3, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10356, #10446 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10635 `Ba <- (Al<=0.6, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=1]` | #10358, #10359, #10360, #10386 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10560 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #10364, #10469, #10471, #10501, #10641, #10651 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10380 `Ba <- (K<=0.9, Mg<=0.9, Si<=0.1, Type<=0) [RHS<=1]` | #10374, #10387, #10633 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10375, #10382, #10450, #10519, #10687 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10376 `Ba <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=1]` | #10493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10379 `Ba <- (Al<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10625 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10384 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #10390, #10392 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10673 `Ba <- (Al<=0.2, Mg<=0.9, Na<=0.5, Si<=0.4) [RHS<=1]` | #10394 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10414 `Ba <- (K<=0.3, Na<=0.9, Si<=0) [RHS<=1]` | #10405, #10573, #10671 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10490 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #10406, #10443, #10638, #10670 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10407, #10677 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10488 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #10409, #10449 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10492 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #10448, #10510, #10596, #10624 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10452 `Ba <- (Al<=0.6, ID<=9, K<=0) [RHS<=1]` | #10604, #10657 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10467, #10476 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10480 `Ba <- (Al<=0.7, Ca<=1, ID<=7, Si<=0.8) [RHS<=1]` | #10470, #10654 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10681 `Ba <- (Ca<=2, ID<=3, Na<=0.5) [RHS<=1]` | #10486, #10496, #10578, #10682 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10580 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #10494, #10523, #10550, #10621 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10505 `Ba <- (Al<=0, K<=0.9, Na<=0.6, Si<=0.5) [RHS<=1]` | #10672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10525 `Ba <- (Ca<=1, Mg<=0.1, Na<=0.4) [RHS<=1]` | #10620 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10530 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #10552 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10548 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #10639 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10563 `Ba <- (ID<=8, K<=0.1, Mg<=0.9) [RHS<=1]` | #10602 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10690 `Ba <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0]` | #10692 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10806 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #10694, #10708, #10812, #10859, #10918 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10852 `Ba <- (Al<=0.6, ID<=1, Mg<=0.2, Si<=0.1) [RHS<=0]` | #10695, #10765, #10767, #10770, #10848 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #10696 `Ba <- (Al<=0.3, ID<=9, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10752, #10753, #10755, #10768, #10798, #10799, #10801, #10846, #10903 | a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 0 | #10701 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #10717, #10791, #10884 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10704 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #10861 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10706 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #10738, #10822, #10823 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10773 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=0.9) [RHS<=0]` | #10707, #10807, #10809, #10817, #10821 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10709 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #10784 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10710 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0]` | #10739, #10838, #10924, #10931 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10711 `Ba <- (Al<=0.1, K<=0.3, Na<=0.9, Si<=0.1) [RHS<=0]` | #10839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10712 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.2) [RHS<=0]` | #10718, #10727, #10775, #10780, #10790, #10840 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10714 `Ba <- (Al<=0.2, K<=0.3, Na<=0.8, Si<=0) [RHS<=0]` | #10783, #10841, #10867, #10887 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10843 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #10715, #10845, #10880, #10881, #10888, #10900, #10901, #10902 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #10720 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #10782, #10819, #10836 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10721 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #10785 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10733 `Ba <- (Al<=0.1, ID<=9, K<=0.7, Na<=0.1) [RHS<=0]` | #10751, #10758, #10803, #10853, #10904 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10744 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #10863, #10913, #10928 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #10907 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #10754, #10764, #10766, #10769, #10800, #10847 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #10860 `Ba <- (Al<=0.2, ID<=2, K<=0, Si<=0.8) [RHS<=0]` | #10756, #10771 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #10914 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #10757, #10802, #10915 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10761 `Ba <- (Al<=0.1, K<=0, Na<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #10762, #10781, #10818, #10929 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #10828 `Ba <- (Al<=0.2, Mg<=0.9, Si<=0, Type<=1) [RHS<=0]` | #10797 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #10824 `Ba <- (Al<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0]` | #10885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10916 `Ba <- (Al<=0.1, ID<=9, Na<=0.5, Si<=0.1) [RHS<=0]` | #10849, #10926 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10941 `Fe <- (Ba<=9) [RHS<=1]` | #10937, #10939, #10940, #10943 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #11031 `Fe <- (Al<=0.2, ID<=7) [RHS<=0]` | #10945 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #10946 `Fe <- (Al<=0.5, ID<=4, Na<=0.9) [RHS<=0]` | #10947 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11156 `Fe <- (Ca<=2, ID<=5, Na<=0.3) [RHS<=0]` | #10948, #11109 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10951 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #10952 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10953 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #11012, #11122 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #10954 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #10982 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10956 `Fe <- (Al<=0.7, Na<=0.4, Si<=0.4) [RHS<=0]` | #11052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10983 `Fe <- (Al<=0.3, Mg<=0.9, Si<=0.4) [RHS<=0]` | #10957, #10968, #10975, #11061 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #10959 `Fe <- (Mg<=0.9, Na<=0) [RHS<=0]` | #11000, #11013, #11029, #11096 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #10960 `Fe <- (Mg<=0.9, Si<=0.1, Type<=2) [RHS<=0]` | #10971, #10985, #11135 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #11136 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #10961, #10970 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10981 `Fe <- (Al<=0.2, Mg<=0.9, Si<=0.9) [RHS<=0]` | #10962, #10966, #11007, #11030, #11042, #11043, #11059, #11068, #11111 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Fe, soglia 0 | #11100 `Fe <- (ID<=9, Mg<=0.7, Na<=0.9) [RHS<=0]` | #10963, #10987, #10988, #11063, #11071, #11102 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10967 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #10974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10984 `Fe <- (Al<=0.4, Mg<=0.9, Si<=0.2) [RHS<=0]` | #10969, #10976 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11146 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #10972, #10980, #10992, #10997, #11010, #11112, #11121, #11150 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10973 `Fe <- (Al<=0.2, Ca<=0, Si<=0.9) [RHS<=0]` | #11143 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10977 `Fe <- (Al<=0.5, Ca<=1, Si<=0.1) [RHS<=0]` | #11028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #10979, #11015, #11049 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11070 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #10986, #11057, #11073, #11079, #11138 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10989 `Fe <- (Al<=0.5, ID<=4, Type<=0) [RHS<=0]` | #11039 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11089 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #10990, #11040 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11134 `Fe <- (Mg<=0.9, Na<=0.8, Si<=0.4) [RHS<=0]` | #10991, #11009, #11016, #11120, #11137, #11144 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #11130 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #10993, #10994, #11005, #11110, #11127, #11128, #11132 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11093 `Fe <- (ID<=8, Mg<=0.5, Si<=0.9) [RHS<=0]` | #10995, #11002, #11003, #11131, #11164 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #11065 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #10996, #11045, #11064, #11141, #11142 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11074 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #10999, #11011, #11114, #11139 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #11004, #11062, #11165 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11163 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #11006 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11008 `Fe <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=0]` | #11092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11017 `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11018 `Fe <- (Al<=0.3, ID<=9, Mg<=0.9) [RHS<=0]` | #11020 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11019 `Fe <- (Al<=0.4, ID<=6, Mg<=0.9) [RHS<=0]` | #11051, #11108 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #11021 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #11037, #11117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11023 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #11103 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #11025, #11067 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11034 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #11036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11069 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #11035, #11090 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11082 `Fe <- (Al<=0.3, ID<=7, Si<=0.9) [RHS<=0]` | #11046 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11077 `Fe <- (ID<=5, K<=0.2) [RHS<=0]` | #11047, #11155 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11157 `Fe <- (Ca<=2, ID<=4, Na<=0.8) [RHS<=0]` | #11048 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11107 `Fe <- (Al<=0.2, Ca<=0, ID<=9) [RHS<=0]` | #11050 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11054 `Fe <- (Na<=0, Si<=0.9, Type<=1) [RHS<=0]` | #11106 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11058 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #11166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11149 `Fe <- (Ca<=1, K<=0, Si<=0.9) [RHS<=0]` | #11060, #11133 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #11075 `Fe <- (ID<=9, K<=0.1) [RHS<=0]` | #11066, #11129 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11083 `Fe <- (Al<=0.3, ID<=9, Si<=0.5) [RHS<=0]` | #11084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11088 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #11123, #11125 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11099 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #11140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11101 `Fe <- (ID<=2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #11154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11104 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Na<=0.9) [RHS<=0]` | #11115 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11151 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #11116 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11124 `Fe <- (Ca<=2, ID<=4, K<=0.7) [RHS<=0]` | #11126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11176 `Type <- (Ba<=9) [RHS<=6]` | #11171, #11173, #11174, #11175 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #11177 `Type <- (K<=0.9, Na<=0, Si<=0.3) [RHS<=5]` | #11179, #11185, #11188, #11191 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #11178 `Type <- (K<=0.9, Na<=0.1, Si<=0.2) [RHS<=5]` | #11180, #11189 | sbilanciata × 2 |
| RHS=Type, soglia 5 | #11181 `Type <- (Al<=0.9, Na<=0.1, Si<=0.1) [RHS<=5]` | #11186 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #11187 `Type <- (Ba<=0, Na<=0.1, Si<=0.2) [RHS<=5]` | #11192 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #11223 `Type <- (Al<=0.7, Mg<=0, Na<=0) [RHS<=2]` | #11220, #11221, #11255, #11257, #11258, #11288 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #11313 `Type <- (ID<=8, K<=0.9, Na<=0.3) [RHS<=1]` | #11294, #11326, #11387 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #11295 `Type <- (ID<=9, Mg<=0.8, Na<=0.4) [RHS<=1]` | #11302 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11315 `Type <- (ID<=3, K<=0.9, Na<=0.8) [RHS<=1]` | #11296, #11297, #11307, #11327, #11369, #11389, #11407 | sbilanciata × 7 |
| RHS=Type, soglia 1 | #11372 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #11298, #11330, #11354, #11375, #11377, #11395, #11397 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11299 `Type <- (Al<=0.9, ID<=9, Na<=0) [RHS<=1]` | #11316, #11328, #11391 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #11309 `Type <- (Al<=0.1, Ca<=1, ID<=9) [RHS<=1]` | #11300, #11376 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11312 `Type <- (ID<=7, K<=0.9, Na<=0.5) [RHS<=1]` | #11301, #11325, #11386 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #11303 `Type <- (Al<=0.1, ID<=6, Na<=0.9) [RHS<=1]` | #11396 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11343 `Type <- (Ca<=0, ID<=6) [RHS<=1]` | #11308, #11336, #11347, #11390 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11365 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #11310, #11331, #11335 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11385 `Type <- (Ca<=2, ID<=2, Na<=0.9) [RHS<=1]` | #11311, #11324 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11314 `Type <- (ID<=8, K<=0.2, Na<=0.5) [RHS<=1]` | #11321, #11339, #11348 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11344, #11346, #11362, #11405 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11358 `Type <- (ID<=1, K<=0.9) [RHS<=1]` | #11319, #11342, #11366, #11378 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #11320 `Type <- (ID<=2, Si<=0.9) [RHS<=1]` | #11364, #11379 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11371 `Type <- (Al<=0.9, ID<=7, Si<=0.1) [RHS<=1]` | #11332, #11374 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #11403 `Type <- (ID<=9, Na<=0.2, Si<=0.3) [RHS<=1]` | #11337, #11393 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11373 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #11338, #11370, #11383, #11384, #11392, #11394, #11400, #11404 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11353, #11382, #11410 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11408 `Type <- (ID<=7, Na<=0.5, Si<=0.9) [RHS<=1]` | #11398, #11399 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11639 `Type <- (ID<=1, Na<=0.7, Si<=0.9) [RHS<=0]` | #11413, #11535, #11553, #11562, #11633 | sbilanciata × 5 |
| RHS=Type, soglia 0 | #11634 `Type <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=0]` | #11414, #11536, #11551 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #11635 `Type <- (Ca<=1, ID<=3, Na<=0.2) [RHS<=0]` | #11416, #11554, #11641 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #11467 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #11417, #11555, #11636, #11642, #11644 | condizione ridondante × 5 |
| RHS=Type, soglia 0 | #11419 `Type <- (Al<=0.9, ID<=2, Na<=0.2) [RHS<=0]` | #11538, #11557, #11563, #11638 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #11435 `Type <- (ID<=6, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0]` | #11423, #11427, #11428, #11436, #11442, #11451, #11452, #11457, #11479, #11510, #11523, #11549, #11605, #11624, #11628 | sbilanciata × 8; condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 0 | #11426 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11434, #11450, #11527 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #11429 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #11437, #11454, #11528 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #11512 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #11443, #11453, #11476, #11530, #11537, #11627 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11444 `Type <- (ID<=6, Mg<=0, Na<=0.1, Si<=0.8) [RHS<=0]` | #11445, #11446, #11482 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11447 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.9) [RHS<=0]` | #11449, #11508, #11509, #11621, #11622 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2 |
| RHS=Type, soglia 0 | #11511 `Type <- (Ca<=1, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #11458, #11589 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11516 `Type <- (ID<=4, Mg<=0, Si<=0.1) [RHS<=0]` | #11473, #11474, #11548, #11602, #11603, #11604 | condizione ridondante × 6 |
| RHS=Type, soglia 0 | #11484 `Type <- (Al<=0.9, ID<=9, K<=0, Mg<=0, Na<=0.6) [RHS<=0]` | #11495, #11534 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11615 `Type <- (Al<=0.8, ID<=8, K<=0, Mg<=0) [RHS<=0]` | #11485, #11540 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #11616 `Type <- (Al<=0.2, ID<=9, K<=0, Mg<=0) [RHS<=0]` | #11486 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11618 `Type <- (Al<=0.2, ID<=8, K<=0, Mg<=0.2) [RHS<=0]` | #11489 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11503 `Type <- (Al<=0.8, ID<=1, Si<=0.1) [RHS<=0]` | #11580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11567 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #11507, #11550, #11558, #11591, #11607, #11617 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Type, soglia 0 | #11513 `Type <- (Ba<=0, ID<=8, K<=0, Mg<=0, Na<=0.9) [RHS<=0]` | #11514, #11573, #11590 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11525 `Type <- (Al<=0.4, ID<=4, Mg<=0.2, Na<=0.3) [RHS<=0]` | #11526 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11552 `Type <- (ID<=2, K<=0, Na<=0.9) [RHS<=0]` | #11566, #11613, #11626 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11569 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #11576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10935 | `Fe <- (Al<=0.9) [RHS<=1]` | 1839 |
| 10941 | `Fe <- (Ba<=9) [RHS<=1]` | 2522 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 79.07%; il minimo è 79.07%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 5408 regole riduce il termine quadratico di circa **4.6 volte** ((11648/5408)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 2791 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_4/soglia_9/rfd_potate_glass_107_4_soglia_9.csv`
