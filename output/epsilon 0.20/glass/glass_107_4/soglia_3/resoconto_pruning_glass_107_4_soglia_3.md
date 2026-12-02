# Potatura semantica delle RFD — glass_107_4, soglia di scoperta X=3

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_3_glass.csv`
- Dataset: `glass_107_4.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 1511 |
| RFD dopo il pruning | 1018 |
| RFD rimosse | 493 |
| Riduzione | 32.6% |
| Gruppi (RHS, soglia RHS) | 34 |
| Cluster totali | 1018 |
| Cluster con più di una RFD | 178 |
| Cluster da una sola RFD | 840 |
| RFD con donor set vuoto (non fuse) | 542 |
| Stima del fattore quadratico (iniziali/finali)^2 | 2.20x |

## Lettura del risultato

La riduzione è 32.6% (493 regole su 1511). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 178 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Type, soglia RHS=0. Cluster di 4 regole; rappresentante scelta: #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 1472 | `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | 3 | 11 | 0.1818 | 0.0000 | **rappresentante** |
| 1491 | `Type <- (Ca<=2, ID<=1, K<=0.3, Mg<=0.3) [RHS<=0]` | 4 | 11 | 0.1818 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #1491 ha 4 attributi LHS contro 3 di #1472, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 4 regole; rappresentante scelta: #671 `Ca <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 670 | `Ca <- (ID<=3, K<=0.1, Na<=0.3, Si<=0.3) [RHS<=2]` | 4 | 11 | 0.5636 | 0.1818 | sbilanciata (somma distanze 0.5636 contro 0.1818) |
| 671 | `Ca <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=2]` | 4 | 9 | 0.1818 | 0.0000 | **rappresentante** |
| 712 | `Ca <- (Al<=0.3, ID<=3, Na<=0.2, Si<=0.3) [RHS<=2]` | 4 | 8 | 0.3111 | 0.0000 | sbilanciata (somma distanze 0.3111 contro 0.1818) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #671 ha la somma di distanze minima (0.1818). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #670 (0.5636). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Mg, soglia 0.3 | #28 `Mg <- (ID<=1, Si<=0) [RHS<=0.3]` | #26, #27, #29, #30, #32, #33, #34, #36, #37, #39, #40, #41, #43, #45, #46, #47, #48, #49, #52, #57, #59, #61, #64, #65 | condizione ridondante × 24 |
| RHS=Mg, soglia 0.3 | #31 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #54 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #35 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #56 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #63 `Mg <- (ID<=2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #38 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #42 `Mg <- (ID<=1, Na<=0) [RHS<=0.3]` | #44, #51, #53 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.3 | #55 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #50 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #58 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #60, #62, #70 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.2 | #91 `Mg <- (Ca<=0, ID<=2, Na<=0) [RHS<=0.2]` | #71, #72, #73, #74, #75, #76, #77, #78, #79, #80, #81, #82, #83, #84, #85, #86, #87, #88, #90, #93, #94, #95, #96, #97, #98, #99 | condizione ridondante × 24; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.2 | #89 `Mg <- (ID<=2, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.2]` | #100 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.1 | #101 `Mg <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #102, #103, #104, #105, #106, #107, #108, #109, #110, #111, #112, #113, #114, #115, #116, #117, #118, #119, #120, #122, #123, #124, #125, #126, #127, #128, #129 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0 | #130 `Mg <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #131, #132, #133, #134, #135, #136 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #139 `Al <- (ID<=2, K<=0, Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.3]` | #143, #148 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #154 `Al <- (Ba<=1, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #161 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #160 `Al <- (Ba<=1, ID<=1, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #165 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #252 `K <- (Al<=0.3, ID<=1, Na<=0.1) [RHS<=0.3]` | #257, #263 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #296 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #253, #255, #256, #259, #260, #261, #262, #264, #265, #267, #269, #270, #271, #274, #275, #283, #284, #287, #293, #294, #295, #302, #303, #304 | condizione ridondante × 24 |
| RHS=K, soglia 0.3 | #268 `K <- (Al<=0.1, Ca<=1, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.3]` | #273, #285 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #282 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #300, #301 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #306 `K <- (Al<=0, ID<=3, Na<=0.3) [RHS<=0.2]` | #305, #307, #308, #309, #310, #311, #313, #314, #317, #318, #319, #320, #321, #325, #334, #337, #348, #351, #355, #360, #363, #369, #374, #376, #378, #383 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.2 | #316 `K <- (Ba<=1, ID<=1, Na<=0) [RHS<=0.2]` | #315, #324, #332, #335, #339, #341, #344, #349, #352, #356, #361, #366, #370, #382, #385 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #367 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #323 | condizione ridondante × 1 |
| RHS=K, soglia 0.2 | #381 `K <- (Ca<=0, ID<=3, Na<=0) [RHS<=0.2]` | #326, #328, #329, #331, #333, #336, #338, #340, #343, #347, #350, #353, #358, #362, #368, #371, #372, #375, #377, #380, #384 | condizione ridondante × 21 |
| RHS=K, soglia 0.1 | #386 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #387, #389, #390, #391, #392, #393, #394, #397, #404, #405, #407, #409, #412, #413, #414, #422, #423, #424, #429, #434, #440, #441, #445, #446, #447, #448, #449, #450, #451, #452 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.1 | #444 `K <- (Al<=0.2, ID<=3, Na<=0.3, Si<=0) [RHS<=0.1]` | #396 | condizione ridondante × 1 |
| RHS=K, soglia 0 | #453 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #454, #456, #457, #458, #459, #460, #462, #463, #469, #475, #476, #479, #480, #482, #484, #491, #492, #493, #494, #495, #497, #498 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #505 `Ca <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=3]` | #541, #573 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #506 `Ca <- (Mg<=0.3, Si<=0, Type<=2) [RHS<=3]` | #514, #534, #571 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #526 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #508, #580 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #539 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.2, Type<=3) [RHS<=3]` | #509, #577 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #510 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #569 `Ca <- (K<=0.1, Na<=0.2, Si<=0.3) [RHS<=3]` | #512, #517 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #513 `Ca <- (K<=0.3, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #575 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #516 `Ca <- (K<=0.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=3]` | #562, #572 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #518 `Ca <- (Al<=0.3, ID<=3, K<=0.2, Na<=0.3) [RHS<=3]` | #519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #524 `Ca <- (Al<=0, Na<=0.2, Type<=0) [RHS<=3]` | #522, #587, #588 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #527 `Ca <- (Al<=0, Si<=0.3, Type<=0) [RHS<=3]` | #529, #561 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #528 `Ca <- (Al<=0.3, Ba<=2, Na<=0.3, Si<=0.3, Type<=1) [RHS<=3]` | #536 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #550 `Ca <- (Mg<=0.2, Na<=0.1, Type<=3) [RHS<=3]` | #531, #552 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #538 `Ca <- (K<=0.2, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=3]` | #537, #578 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #543 `Ca <- (K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=3]` | #542, #584 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #555 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=2) [RHS<=3]` | #557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #568 `Ca <- (K<=0, Na<=0.3, Si<=0.3) [RHS<=3]` | #581 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #592 `Ca <- (Al<=0.3, ID<=1, Na<=0.2) [RHS<=2]` | #667, #669 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #595 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=2]` | #708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #604 `Ca <- (Al<=0, Ba<=1, Mg<=0.2, Si<=0.3) [RHS<=2]` | #648 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #605 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.2) [RHS<=2]` | #686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #606 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=2]` | #687 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #610 `Ca <- (Al<=0.3, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #611, #623 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #641 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #613, #678, #710 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #614 `Ca <- (Al<=0.1, K<=0.1, Na<=0.3, Si<=0) [RHS<=2]` | #704 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #615 `Ca <- (Al<=0.3, K<=0.1, Na<=0.2, Si<=0) [RHS<=2]` | #616, #617, #620, #718 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #621 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #627, #628 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #626 `Ca <- (Ba<=0, K<=0, Na<=0.3, Si<=0.3, Type<=2) [RHS<=2]` | #629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #698 `Ca <- (Ba<=0, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=2]` | #630, #632 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #699 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=2]` | #631 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #668 `Ca <- (Al<=0.3, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #633, #702 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #634 `Ca <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #692, #701 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #635 `Ca <- (Al<=0, K<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #719 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Si<=0.3, Type<=3) [RHS<=2]` | #647, #649 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #714 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #650, #659 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #651 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.3, Si<=0.1, Type<=3) [RHS<=2]` | #660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #674 `Ca <- (Al<=0.3, Na<=0.3, Si<=0, Type<=2) [RHS<=2]` | #657 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #661 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #679 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #664 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.1, Si<=0.1) [RHS<=2]` | #717 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #671 `Ca <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.3) [RHS<=2]` | #670, #707, #712 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #672 `Ca <- (ID<=3, K<=0.3, Na<=0.3, Si<=0.2) [RHS<=2]` | #706, #711 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #673 `Ca <- (K<=0.3, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=2]` | #684, #703 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #676 `Ca <- (Al<=0.1, Na<=0.2, Si<=0.1, Type<=1) [RHS<=2]` | #677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #756 `Ca <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3) [RHS<=1]` | #720 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #851 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #723 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #724 `Ca <- (Al<=0, Ba<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #729 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.3, Si<=0.3) [RHS<=1]` | #848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #734 `Ca <- (ID<=3, K<=0.3, Mg<=0.3, Na<=0.3) [RHS<=1]` | #788, #807, #859 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #818 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3) [RHS<=1]` | #736, #737, #823 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #739 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.3, Si<=0.1) [RHS<=1]` | #841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #740 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #778 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #741 `Ca <- (Al<=0, Ba<=0, Mg<=0.3, Si<=0.3) [RHS<=1]` | #862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #742 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.3) [RHS<=1]` | #779 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #743 `Ca <- (Al<=0.3, Ba<=1, Mg<=0.2, Si<=0) [RHS<=1]` | #840 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #747 `Ca <- (Al<=0, K<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #749 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #795, #796, #800, #812 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #750 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #794 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #786 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #757 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #759 `Ca <- (Ba<=1, ID<=2, Mg<=0.3, Na<=0.2) [RHS<=1]` | #824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #760 `Ca <- (Ba<=1, ID<=1, Mg<=0.3, Na<=0.3) [RHS<=1]` | #825, #869, #880 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #783 `Ca <- (Al<=0.3, Ba<=0, ID<=1, Si<=0.3) [RHS<=1]` | #770, #850 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #782 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.3) [RHS<=1]` | #849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #784 `Ca <- (Al<=0.2, Ba<=0, ID<=2, Si<=0.2) [RHS<=1]` | #852, #877 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #828 `Ca <- (K<=0.2, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #785, #887 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #811 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.3, Si<=0) [RHS<=1]` | #787 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #836 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #798 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #804 `Ca <- (K<=0, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=1]` | #830 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #805 `Ca <- (K<=0.1, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=1]` | #810 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #853 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Si<=0.3) [RHS<=1]` | #813, #814, #854 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #820 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #861 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #821 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #834 `Ca <- (Al<=0, Na<=0.2, Si<=0.2, Type<=1) [RHS<=1]` | #874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #882 `Ca <- (Al<=0.2, ID<=3, Na<=0.2, Si<=0.3) [RHS<=1]` | #860 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #866 `Ca <- (Ba<=1, ID<=2, Na<=0.1, Si<=0.3) [RHS<=1]` | #881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #872 `Ca <- (Al<=0.3, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #980 `Ca <- (ID<=3, K<=0.3, Mg<=0.2, Na<=0.2, Si<=0.2) [RHS<=0]` | #888 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #889 `Ca <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.1, Si<=0.1) [RHS<=0]` | #1029 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #984 `Ca <- (Al<=0.2, ID<=1, K<=0, Si<=0.3) [RHS<=0]` | #890, #892, #897, #1028 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #933 `Ca <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0]` | #895, #963, #988 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #898 `Ca <- (Al<=0.3, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #1007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #1014 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #899 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #1012 `Ca <- (Al<=0.1, ID<=3, Na<=0.2, Si<=0.1) [RHS<=0]` | #904 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #977 `Ca <- (Al<=0, Ba<=0, ID<=2, Si<=0.3) [RHS<=0]` | #909, #918, #987, #1015, #1024 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #1001 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #985 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #994 `Ca <- (Al<=0.3, ID<=3, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0]` | #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #1040 `Ba <- (Fe<=3) [RHS<=3]` | #1036, #1039 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1043 `Ba <- (Ca<=0, Si<=0.3) [RHS<=2]` | #1047 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1050 `Ba <- (Al<=0.2, Ca<=2, Na<=0.3) [RHS<=2]` | #1091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1053 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #1067, #1095 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1056 `Ba <- (Al<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1066 `Ba <- (Al<=0.1, Ca<=1, Si<=0.3) [RHS<=2]` | #1058, #1082 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1063 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #1074 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1070 `Ba <- (Si<=0, Type<=1) [RHS<=2]` | #1097 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #1098 `Ba <- (Ca<=1, K<=0.2, Na<=0.3) [RHS<=2]` | #1073, #1092 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1076 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.3) [RHS<=2]` | #1075, #1089 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #1111 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #1083, #1093 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #1088 `Ba <- (Al<=0.3, Ca<=2, K<=0) [RHS<=2]` | #1084, #1107 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #1086 `Ba <- (Al<=0.1, Ca<=3, K<=0.3) [RHS<=2]` | #1102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1207 `Ba <- (Ca<=2, ID<=3, Na<=0.3) [RHS<=1]` | #1114, #1152 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #1117 `Ba <- (Al<=0.3, Na<=0.3, Si<=0) [RHS<=1]` | #1191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1120 `Ba <- (Al<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #1159 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1121 `Ba <- (Al<=0.2, Na<=0.2, Si<=0.3) [RHS<=1]` | #1160 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1122 `Ba <- (Al<=0.3, Mg<=0.3, Na<=0) [RHS<=1]` | #1132 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1124 `Ba <- (Al<=0, K<=0.3, Si<=0.3) [RHS<=1]` | #1178 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1126 `Ba <- (ID<=3, K<=0.3, Si<=0.3) [RHS<=1]` | #1187 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1128 `Ba <- (Al<=0, Ca<=1, Na<=0.3) [RHS<=1]` | #1137 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1129 `Ba <- (Al<=0.3, Ca<=0, Na<=0.3) [RHS<=1]` | #1134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1131 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.3, Type<=3) [RHS<=1]` | #1151 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1135 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.3, Type<=3) [RHS<=1]` | #1167 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1138 `Ba <- (K<=0.3, Si<=0.3, Type<=0) [RHS<=1]` | #1206 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1148 `Ba <- (Al<=0.1, Ca<=0, Mg<=0.3) [RHS<=1]` | #1154, #1161, #1164, #1181, #1188 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #1162 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #1182 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1163 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #1205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1168 `Ba <- (Ca<=3, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #1173, #1175, #1186 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #1171 `Ba <- (Al<=0.1, Mg<=0.3, Type<=0) [RHS<=1]` | #1179 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #1184 `Ba <- (Al<=0, Mg<=0.3, Si<=0.3, Type<=1) [RHS<=1]` | #1195 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1185 `Ba <- (Al<=0.2, Mg<=0.3, Si<=0.2, Type<=1) [RHS<=1]` | #1196 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #1189 `Ba <- (Al<=0.1, ID<=3, Mg<=0.3) [RHS<=1]` | #1204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1215 `Ba <- (Al<=0.2, Na<=0.3, Si<=0) [RHS<=0]` | #1229, #1249 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1220 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #1234, #1261 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #1253 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #1221, #1257, #1277, #1301, #1303 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #1223 `Ba <- (Al<=0, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0]` | #1235, #1244 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #1239 `Ba <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0]` | #1242, #1275, #1279, #1304 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #1271 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Si<=0.2) [RHS<=0]` | #1246, #1260, #1302 | condizione ridondante × 3 |
| RHS=Ba, soglia 0 | #1247 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #1248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1262 `Ba <- (Al<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0]` | #1265, #1272, #1282, #1288 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #1269 `Ba <- (Al<=0, K<=0.3, Mg<=0.3, Si<=0.3) [RHS<=0]` | #1305 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #1273 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.3, Na<=0) [RHS<=0]` | #1289, #1298 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 1 | #1313 `Fe <- (Ba<=3) [RHS<=1]` | #1309, #1312 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1321 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #1373 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1344 `Fe <- (Al<=0.3, Si<=0.3, Type<=2) [RHS<=0]` | #1323, #1352 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #1324 `Fe <- (Mg<=0.3, Na<=0) [RHS<=0]` | #1369 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #1328 `Fe <- (Al<=0.2, Ca<=1, Na<=0.3) [RHS<=0]` | #1342 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1336 `Fe <- (K<=0.3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1358 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1338 `Fe <- (K<=0.3, Na<=0.2, Si<=0.3) [RHS<=0]` | #1359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1345 `Fe <- (K<=0.1, Si<=0.3, Type<=2) [RHS<=0]` | #1362 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1347 `Fe <- (ID<=3, K<=0.3) [RHS<=0]` | #1360 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #1357 `Fe <- (Ca<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #1361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #1380 `Type <- (Al<=0.3, Mg<=0, Na<=0) [RHS<=2]` | #1405 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #1432 `Type <- (ID<=3, K<=0.3, Na<=0.3) [RHS<=1]` | #1451 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1437 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #1449 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #1439 `Type <- (Ba<=1, ID<=3, Na<=0.3) [RHS<=1]` | #1452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1460 `Type <- (ID<=3, K<=0.3, Na<=0.2) [RHS<=0]` | #1456, #1500, #1505 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #1501 `Type <- (Ca<=1, ID<=2, Na<=0.3) [RHS<=0]` | #1457, #1461 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #1458 `Type <- (ID<=1, Mg<=0.3, Na<=0.3) [RHS<=0]` | #1503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #1502 `Type <- (Ca<=2, ID<=2, Na<=0.2) [RHS<=0]` | #1459, #1467 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #1506 `Type <- (ID<=1, Na<=0.3, Si<=0.3) [RHS<=0]` | #1462, #1481 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #1468 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #1470, #1490 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #1471 `Type <- (Ca<=2, ID<=2, K<=0) [RHS<=0]` | #1493 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #1472 `Type <- (Ca<=1, ID<=1, K<=0.3) [RHS<=0]` | #1483, #1491, #1496 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #1474 `Type <- (Ca<=1, ID<=3, Na<=0.3, Si<=0.2) [RHS<=0]` | #1475, #1504 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 0 | #1495 `Type <- (ID<=2, K<=0.3, Mg<=0) [RHS<=0]` | #1480, #1492 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #1494 `Type <- (Al<=0.3, ID<=2, K<=0) [RHS<=0]` | #1498, #1499 | condizione ridondante × 2 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 1309 | `Fe <- (Ca<=3) [RHS<=1]` | 2069 |
| 1315 | `Fe <- (Type<=3) [RHS<=1]` | 1802 |

Copertura: Cov(A→B) = 64.22%, Cov(B→A) = 80.85%; il minimo è 64.22%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 1511 a 1018 regole riduce il termine quadratico di circa **2.2 volte** ((1511/1018)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 542 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_107_4/soglia_3/rfd_potate_glass_107_4_soglia_3.csv`
