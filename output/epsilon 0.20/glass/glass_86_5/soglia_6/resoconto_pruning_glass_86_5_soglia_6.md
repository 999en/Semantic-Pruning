# Potatura semantica delle RFD — glass_86_5, soglia di scoperta X=6

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_6_glass.csv`
- Dataset: `glass_86_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 5763 |
| RFD dopo il pruning | 3078 |
| RFD rimosse | 2685 |
| Riduzione | 46.6% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 3078 |
| Cluster con più di una RFD | 804 |
| Cluster da una sola RFD | 2274 |
| RFD con donor set vuoto (non fuse) | 1655 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.51x |

## Lettura del risultato

La riduzione è 46.6% (2685 regole su 5763). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 804 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ca, soglia RHS=2. Cluster di 2 regole; rappresentante scelta: #3627 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3471 | `Ca <- (Al<=0.3, Ba<=1, K<=0.4, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | 6 | 175 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 3627 | `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | 5 | 181 | 0.0000 | 0.0000 | **rappresentante** |

La regola #3471 ha 6 attributi LHS contro 5 di #3627, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ca, soglia RHS=1. Cluster di 8 regole; rappresentante scelta: #3821 `Ca <- (Al<=0.6, ID<=4, K<=0.6, Mg<=0.2, Si<=0.3) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 3666 | `Ca <- (Al<=0.6, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | 5 | 17 | 0.3640 | 0.0000 | sbilanciata (somma distanze 0.3640 contro 0.1875) |
| 3821 | `Ca <- (Al<=0.6, ID<=4, K<=0.6, Mg<=0.2, Si<=0.3) [RHS<=1]` | 5 | 13 | 0.1875 | 0.0000 | **rappresentante** |
| 3823 | `Ca <- (Al<=0.6, ID<=4, K<=0.2, Mg<=0.6, Si<=0.3) [RHS<=1]` | 5 | 13 | 0.1875 | 0.0000 | a parità di distanza, si tiene la prima nell'ordine del file |
| 3824 | `Ca <- (Al<=0.5, ID<=5, K<=0.2, Mg<=0.6, Si<=0.3) [RHS<=1]` | 5 | 16 | 1.3125 | 0.1875 | sbilanciata (somma distanze 1.3125 contro 0.1875) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #3821 ha la somma di distanze minima (0.1875). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #3824 (1.3125). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.6 | #26 `Na <- (Al<=0.1, Ca<=0, Mg<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #18 | condizione ridondante × 1 |
| RHS=Na, soglia 0.6 | #28 `Na <- (Al<=0.1, ID<=4, K<=0, Si<=0.1) [RHS<=0.6]` | #21, #22 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.6 | #96 `Mg <- (Al<=0.2, Ca<=0, ID<=6, K<=0.2, Na<=0.6) [RHS<=0.6]` | #97, #98 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #111 `Mg <- (ID<=5, K<=0.1, Na<=0) [RHS<=0.5]` | #138 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #178 `Mg <- (Ca<=0, ID<=1, Na<=0.6) [RHS<=0.5]` | #115, #125, #127, #169, #194, #202 | condizione ridondante × 6 |
| RHS=Mg, soglia 0.5 | #170 `Mg <- (Al<=0.1, ID<=1, K<=0) [RHS<=0.5]` | #117, #132, #164, #168, #172 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.5 | #118 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.5]` | #199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #190 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #119, #129, #135 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.5 | #123 `Mg <- (Al<=0.6, Ca<=0, ID<=5, Na<=0.6, Si<=0.5) [RHS<=0.5]` | #143 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #195 `Mg <- (Al<=0.3, Ca<=0, ID<=3, Na<=0.6) [RHS<=0.5]` | #124, #144, #145, #149, #150, #154, #156, #158 | condizione ridondante × 8 |
| RHS=Mg, soglia 0.5 | #131 `Mg <- (Ca<=2, ID<=1, Na<=0.6, Si<=0.3) [RHS<=0.5]` | #134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #136 `Mg <- (Al<=0.3, ID<=3, K<=0, Na<=0.3) [RHS<=0.5]` | #140, #141 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.5 | #159 `Mg <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.2) [RHS<=0.5]` | #155, #175 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #171 `Mg <- (Al<=0.6, ID<=2, K<=0, Na<=0.6, Si<=0.5) [RHS<=0.5]` | #173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #188 `Mg <- (ID<=5, Na<=0, Si<=0.1) [RHS<=0.5]` | #183, #185, #196, #198 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.4 | #215 `Mg <- (Ca<=0, ID<=3, Na<=0.6, Si<=0.3) [RHS<=0.4]` | #206 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #220 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #225 `Mg <- (Fe<=0, ID<=1, Si<=0.1) [RHS<=0.4]` | #237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #273 `Mg <- (ID<=1, Na<=0) [RHS<=0.3]` | #244, #259, #270, #274, #309 | condizione ridondante × 5 |
| RHS=Mg, soglia 0.3 | #304 `Mg <- (Al<=0.3, ID<=1, Si<=0.1) [RHS<=0.3]` | #245, #263, #293 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Mg, soglia 0.3 | #258 `Mg <- (Ca<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #251, #279, #280, #314 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #260 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #302, #303, #318, #319 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.3 | #266 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #298 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #267 `Mg <- (ID<=1, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.3]` | #299 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #269 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #325 `Mg <- (Ca<=1, ID<=3, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #275 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #276 `Mg <- (Al<=0.1, Ca<=1, ID<=5, K<=0.1, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #291 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #307 `Mg <- (Al<=0.1, ID<=2, Si<=0.1) [RHS<=0.3]` | #321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #384 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #327, #328 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #354 `Mg <- (Al<=0.2, ID<=2, K<=0.3, Na<=0) [RHS<=0.2]` | #329, #334, #346, #355, #366, #367, #378, #382, #388 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.2 | #341 `Mg <- (Ca<=0, ID<=1, Na<=0.5, Si<=0.2) [RHS<=0.2]` | #337 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #351 `Mg <- (ID<=1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #376 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.2 | #370 `Mg <- (Al<=0.1, ID<=3, K<=0, Na<=0.2, Si<=0.3) [RHS<=0.2]` | #357, #358, #369, #374, #394 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.2 | #381 `Mg <- (ID<=1, Na<=0.2, Si<=0.1) [RHS<=0.2]` | #379, #386 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.1 | #395 `Mg <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #396, #432, #443, #444, #445, #451, #452, #454, #455, #457 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.1 | #448 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #526 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #471, #472, #475, #476, #477, #478, #479, #481, #529, #575, #621, #627, #658, #661 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.6 | #485 `Al <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=0.6]` | #677, #678, #694 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #494 `Al <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.2) [RHS<=0.6]` | #501, #503, #522, #623 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #495 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #500, #523, #550, #712 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #506 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #653, #673 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #520 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #507, #509, #548, #549, #555, #576, #608, #610, #654, #674, #676 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #512 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #660, #681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #528 `Al <- (Ba<=0, K<=0, Na<=0, Si<=0.1, Type<=2) [RHS<=0.6]` | #708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #531 `Al <- (Ba<=0, Ca<=2, ID<=2, Mg<=0.1, Si<=0.1) [RHS<=0.6]` | #667, #715 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #601 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #532, #669, #687, #698, #699 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #609 `Al <- (ID<=3, K<=0, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #541, #542, #543, #545, #546, #556, #557, #611, #626, #657, #659, #662 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #544 `Al <- (Ba<=0, ID<=1, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0.6]` | #547, #606, #688 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #579 `Al <- (Ba<=0, ID<=6, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #685, #693 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #586 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #612 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #587 `Al <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=0.6]` | #613 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #590 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #714 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #602 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #615, #700 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #682 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #622, #624, #684, #690 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.6 | #686 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #771 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.1) [RHS<=0.5]` | #723, #726, #788, #793, #801, #815, #835, #836, #840, #841, #850 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.5 | #740 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #743, #744, #774, #854, #880 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #745 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #756, #885 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #828 `Al <- (Ca<=2, ID<=1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #748, #789, #830, #844, #851, #902, #903 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.5 | #752 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #863, #878 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #755 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.5]` | #867, #879 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #759 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.2, Si<=0.4) [RHS<=0.5]` | #877 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #796 `Al <- (Ba<=0, Mg<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.5]` | #810 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #812 `Al <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=0.5]` | #862 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #882 `Al <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.1) [RHS<=0.5]` | #849 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #865 `Al <- (ID<=5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.5]` | #887, #892 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #876 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=0.6, Si<=0.4) [RHS<=0.5]` | #911 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #897 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0.5]` | #914 | condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #944 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.4]` | #974, #1003 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #945 `Al <- (Ca<=2, ID<=5, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #975, #1004 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.4 | #976 `Al <- (ID<=6, K<=0, Mg<=0.1, Na<=0.2, Si<=0.1) [RHS<=0.4]` | #984, #986, #1023 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #990 `Al <- (ID<=2, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #1010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.4 | #1014 `Al <- (Ba<=0, ID<=1, Mg<=0, Na<=0.4, Si<=0.6) [RHS<=0.4]` | #1015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #1044 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #1065, #1071 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #1166 `Si <- (ID<=3, Mg<=0.2, Na<=0) [RHS<=0.6]` | #1169, #1170, #1176, #1177, #1188, #1202, #1206 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #1167 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #1174, #1180 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #1168 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1175, #1181 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #1204 `Si <- (Al<=0.1, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1205, #1208 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.5 | #1216 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=1) [RHS<=0.5]` | #1222, #1223, #1224, #1268, #1270, #1271, #1272 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 0.5 | #1229 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #1237, #1247, #1269 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #1233 `Si <- (Al<=0.1, ID<=1, K<=0, Na<=0.2) [RHS<=0.5]` | #1241, #1246, #1250, #1253, #1255 | condizione ridondante × 5 |
| RHS=Si, soglia 0.5 | #1238 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.2, Na<=0.3) [RHS<=0.5]` | #1252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #1301 `Si <- (Al<=0, Mg<=0, Na<=0, Type<=0) [RHS<=0.4]` | #1291, #1310, #1311, #1312, #1313, #1314, #1315, #1316, #1317, #1318 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 4 |
| RHS=Si, soglia 0.3 | #1332 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #1333, #1342, #1343, #1344, #1345, #1354, #1355, #1356, #1357, #1358, #1359, #1360 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.2 | #1362 `Si <- (Al<=0, ID<=1, Na<=0) [RHS<=0.2]` | #1364 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1584 `K <- (Al<=0.6, Ca<=1, ID<=6, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1366, #1689 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1367 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #1644 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1368 `K <- (Al<=0.6, ID<=2, Na<=0.2) [RHS<=0.6]` | #1523 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1370 `K <- (Al<=0.6, ID<=1, Na<=0.4) [RHS<=0.6]` | #1524 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1405 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #1371, #1427 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1496 `K <- (Al<=0.5, ID<=3, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1372, #1374, #1658 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1373 `K <- (Al<=0.2, ID<=6, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1528, #1745 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1648 `K <- (Al<=0.6, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1375, #1654, #1891 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1376 `K <- (Al<=0.6, ID<=5, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1379, #1530, #1643 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #1495 `K <- (Al<=0.1, ID<=4, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1377, #1529, #1645 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1889 `K <- (Ba<=1, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1378, #1527, #1532, #1538, #1646, #1652, #1693, #1696 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1467 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #1380, #1559, #1716, #1718, #1815, #1818 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1509 `K <- (Al<=0.2, Ca<=1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1381, #1423, #1426, #1814, #1900 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1382 `K <- (Al<=0.6, Ba<=0, Mg<=0.6, Na<=0) [RHS<=0.6]` | #1451, #1879 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1383 `K <- (Al<=0.6, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #1819 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1440 `K <- (Al<=0.1, Si<=0, Type<=3) [RHS<=0.6]` | #1384, #1401, #1428, #1596, #1663, #1736, #1744, #1823 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #1389 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #1386, #1778, #1789, #1811, #1836 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1452 `K <- (Al<=0.3, Ca<=0, Si<=0) [RHS<=0.6]` | #1387, #1466, #1717, #1806, #1888 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1539 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #1388, #1537, #1769 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1897 `K <- (Ca<=1, ID<=2, Na<=0.6) [RHS<=0.6]` | #1390, #1463, #1610, #1740 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1464 `K <- (Ca<=0, Na<=0) [RHS<=0.6]` | #1391, #1394, #1395, #1413, #1437, #1444, #1453, #1454, #1465, #1514, #1660, #1681, #1683, #1686, #1713, #1714, #1715, #1734, #1748, #1751, #1766, #1785, #1877, #1880, #1895 | condizione ridondante × 25 |
| RHS=K, soglia 0.6 | #1392 `K <- (Al<=0.1, Na<=0, Si<=0.6) [RHS<=0.6]` | #1692, #1701 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1393 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #1518, #1601, #1775, #1784, #1850 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1396 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #1515 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1398 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #1438, #1473, #1477, #1478, #1482, #1483, #1486, #1489, #1510, #1521, #1522, #1572, #1594, #1598, #1602, #1606, #1627, #1634, #1635, #1637, #1638, #1659, #1732, #1756, #1760, #1765, #1767, #1799, #1804, #1821, #1822, #1833, #1835, #1837, #1838, #1839, #1842, #1844, #1845, #1852, #1875, #1878, #1882, #1883 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=K, soglia 0.6 | #1399 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1508, #1549, #1551, #1721, #1724, #1774, #1868 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #1400 `K <- (Al<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1870 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1403 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #1719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1404 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #1720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1700 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #1406, #1409, #1416, #1417, #1447, #1450, #1455, #1459, #1460, #1461, #1480, #1505, #1561, #1605, #1661, #1662, #1709, #1710, #1712, #1737, #1742, #1743, #1749, #1752, #1753, #1790, #1800, #1808, #1809, #1810, #1827, #1847, #1898, #1899 | condizione ridondante × 34 |
| RHS=K, soglia 0.6 | #1407 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.4) [RHS<=0.6]` | #1540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1408 `K <- (Ca<=1, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1499, #1887 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1410 `K <- (Ca<=1, ID<=3, Mg<=0.6, Na<=0.6) [RHS<=0.6]` | #1546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1411 `K <- (Ca<=1, ID<=6, Mg<=0.6, Na<=0.1) [RHS<=0.6]` | #1500, #1502, #1616, #1741, #1884 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1491 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=0.6) [RHS<=0.6]` | #1412, #1490, #1492, #1493, #1666, #1825 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1439 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #1414 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1418 `K <- (Ba<=1, ID<=2, Mg<=0.6, Na<=0.2) [RHS<=0.6]` | #1497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1513 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #1419, #1420, #1421, #1678, #1764 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1507 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #1422, #1425 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1424 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #1552 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1846 `K <- (Ca<=1, Na<=0, Si<=0.6) [RHS<=0.6]` | #1429 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1707 `K <- (Ca<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #1430, #1441, #1624 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1708 `K <- (Ca<=1, Mg<=0.6, Na<=0) [RHS<=0.6]` | #1431, #1629, #1768 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1432 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #1504, #1641 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1436 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #1682, #1776 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1442 `K <- (Ca<=1, Mg<=0, Na<=0.6, Si<=0.6) [RHS<=0.6]` | #1612, #1614 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1443 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1471, #1792 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1733 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1445, #1758 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1446 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1798 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1448 `K <- (Ca<=1, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1449 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #1631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1608 `K <- (Al<=0.6, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #1456, #1503, #1730 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1731 `K <- (Al<=0.6, Ba<=0, Mg<=0.4, Si<=0.4, Type<=3) [RHS<=0.6]` | #1457, #1675, #1863 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1759 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #1469, #1534, #1797 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1470 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0.6]` | #1793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1472 `K <- (Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #1484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1475 `K <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0.1, Type<=4) [RHS<=0.6]` | #1583, #1783 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1590 `K <- (Al<=0.6, Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=0.6]` | #1476, #1578, #1579, #1593, #1796 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1761 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #1479, #1589, #1603, #1636, #1794 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #1571 `K <- (Al<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #1485, #1600 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1604 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #1487, #1588 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1639 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #1488 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1750 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #1494, #1830 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1498 `K <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #1611, #1613 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1506 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #1555 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1511 `K <- (Al<=0.6, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1569, #1591, #1787 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1516 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1517 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #1566 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1558 `K <- (Ca<=2, ID<=1, Si<=0.2) [RHS<=0.6]` | #1519, #1545, #1647, #1649, #1665, #1679, #1702, #1703 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1520 `K <- (Al<=0, Ca<=1, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #1550, #1755 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1688 `K <- (Al<=0.6, Ba<=0, ID<=6, Mg<=0.4, Na<=0.4) [RHS<=0.6]` | #1531, #1690, #1691, #1698, #1746 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1533 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #1853 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1536 `K <- (Al<=0.2, Mg<=0.6, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1890 `K <- (Ba<=1, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #1541, #1542, #1615, #1694, #1695, #1886 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1560 `K <- (Ca<=1, ID<=5, Si<=0.1) [RHS<=0.6]` | #1543, #1617, #1619, #1642, #1699, #1771 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #1812 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.6) [RHS<=0.6]` | #1544, #1618, #1620, #1622, #1772, #1805, #1807 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #1547 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.6) [RHS<=0.6]` | #1621, #1697, #1770 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1548 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1592 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #1554, #1576 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1557 `K <- (Ca<=2, ID<=6, Si<=0) [RHS<=0.6]` | #1597, #1650, #1680, #1704, #1722, #1813 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1816 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.6) [RHS<=0.6]` | #1562, #1706 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1817 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.6) [RHS<=0.6]` | #1563, #1565, #1667, #1705 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1568 `K <- (Al<=0.6, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #1599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1570 `K <- (Al<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #1873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1763 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #1575, #1779, #1795 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #1865 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1577, #1581, #1780, #1781 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #1677 `K <- (Al<=0.3, Ba<=2, Mg<=0.4, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #1582, #1782, #1866 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1585 `K <- (Al<=0, Ba<=0, Mg<=0.4) [RHS<=0.6]` | #1762, #1791, #1803, #1820, #1840, #1843, #1869 | condizione ridondante × 7 |
| RHS=K, soglia 0.6 | #1607 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=0.6) [RHS<=0.6]` | #1669 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1609 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #1684 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1651 `K <- (Al<=0.6, ID<=3, Na<=0.4, Si<=0.3) [RHS<=0.6]` | #1885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1653 `K <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #1893 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1656 `K <- (Ba<=0, ID<=5, Si<=0.2, Type<=0) [RHS<=0.6]` | #1894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1657 `K <- (Al<=0.4, Ca<=1, ID<=5, Si<=0.6) [RHS<=0.6]` | #1687 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1728 `K <- (Al<=0.6, Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #1664, #1739, #1826, #1834 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #1668 `K <- (Al<=0.4, Ba<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #1671, #1856, #1858 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1673 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #1670, #1674, #1859, #1861, #1862 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #1672 `K <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #1860 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1676 `K <- (Al<=0.6, Ba<=0, Mg<=0.6, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #1901 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1711 `K <- (Ca<=1, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #1841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1723 `K <- (Al<=0.5, Ba<=2, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #1725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1788 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1726 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1735 `K <- (Al<=0.6, ID<=1, Si<=0.2) [RHS<=0.6]` | #1757, #1849 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1773 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=0.2) [RHS<=0.6]` | #1777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #1831 `K <- (Al<=0.5, Ca<=1, ID<=6, Mg<=0.3) [RHS<=0.6]` | #1801, #1802 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #1824 `K <- (Al<=0.2, Ba<=1, Ca<=1, ID<=5) [RHS<=0.6]` | #1829, #1832 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #1876 `K <- (Al<=0.6, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #1864 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #1872 `K <- (Al<=0.2, Mg<=0.3, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #1881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1902 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #1903 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1905 `K <- (Al<=0.1, ID<=4, Na<=0.1) [RHS<=0.5]` | #1941, #1981, #2039 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #1906 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #1939, #2031, #2048 | condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #1913 `K <- (Al<=0, Na<=0.2, Si<=0.1) [RHS<=0.5]` | #1907, #1912, #1914, #1917, #1922, #1928, #1932, #1937, #1942, #1943, #1947, #1955, #1956, #1964, #1969, #1976, #1979, #1984, #1993, #2001, #2003, #2016, #2028, #2030, #2045, #2046 | condizione ridondante × 22; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.5 | #1968 `K <- (Al<=0.1, ID<=4, Mg<=0.6, Na<=0.3) [RHS<=0.5]` | #1908, #1909, #1978, #2021, #2047, #2049 | condizione ridondante × 4; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1962 `K <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0.5]` | #1910, #1967, #1974, #1977, #1983, #1990, #1994, #2004, #2017, #2040, #2041, #2042, #2054 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1936 `K <- (Ca<=0, Mg<=0, Na<=0.1) [RHS<=0.5]` | #1911, #1920, #1923, #1934, #1938, #1945, #1948, #1951, #1952, #1954, #1958, #1966, #1980, #1982, #1987, #1988, #1995, #1997, #2005, #2007, #2014, #2015, #2051, #2053 | condizione ridondante × 19; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.5 | #1915 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #1921, #1925, #1929, #1935, #1946, #1953, #1959, #1960, #1965, #1986, #1998, #2002, #2006, #2011, #2022, #2037 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #1916 `K <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0.5]` | #1950, #1961, #2012, #2019, #2025, #2026, #2034, #2035 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #1918 `K <- (Ca<=2, ID<=3, Mg<=0.6, Na<=0.1) [RHS<=0.5]` | #1931, #1970, #1973, #1975, #1991 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1919 `K <- (Ca<=1, ID<=6, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #1926, #1972 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #1933 `K <- (Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.5]` | #1924, #1999, #2009 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #1927 `K <- (Al<=0.1, Ba<=0, ID<=6, Mg<=0.6, Na<=0.2) [RHS<=0.5]` | #1989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #2050 `K <- (Ca<=1, ID<=2, Na<=0.1) [RHS<=0.5]` | #1930 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #2008 `K <- (Al<=0.1, Ba<=0, ID<=1) [RHS<=0.5]` | #1944 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #1949 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #2036 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #2018 `K <- (Ca<=2, Na<=0.1, Si<=0) [RHS<=0.5]` | #1957, #1963, #1985, #2000, #2010 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #1971 `K <- (Al<=0.1, Ba<=0, ID<=6, Mg<=0) [RHS<=0.5]` | #2013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #2032 `K <- (Ba<=1, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #1992, #1996, #2020, #2029, #2043 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #2052 `K <- (Ca<=0, ID<=1, Na<=0.6) [RHS<=0.5]` | #2027, #2033 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #2056 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #2057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2058 `K <- (Al<=0.2, ID<=3, Na<=0) [RHS<=0.4]` | #2059, #2061, #2062, #2067, #2070, #2071, #2074, #2075, #2076, #2079, #2081, #2083, #2084, #2085, #2086, #2088, #2089, #2090, #2092, #2096, #2099, #2100, #2110, #2115, #2122, #2123, #2132, #2135, #2136, #2137, #2148, #2149, #2150, #2153, #2154, #2164, #2165, #2168, #2169, #2171, #2174, #2175, #2178, #2181, #2182, #2183, #2191, #2194, #2195, #2197, #2198 | condizione ridondante × 46; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.4 | #2200 `K <- (Ca<=2, ID<=2, Na<=0) [RHS<=0.4]` | #2060, #2064, #2065, #2068, #2078, #2103, #2105, #2108, #2111, #2114, #2117, #2120, #2121, #2125, #2127, #2129, #2131, #2133, #2141, #2144, #2152, #2155, #2156, #2157, #2158, #2159, #2160, #2161, #2162, #2163, #2167, #2184, #2185, #2186, #2187, #2188, #2190, #2192, #2193 | condizione ridondante × 39 |
| RHS=K, soglia 0.4 | #2109 `K <- (Al<=0, Ca<=0, Si<=0) [RHS<=0.4]` | #2063, #2077, #2101, #2104, #2106, #2112, #2116, #2118, #2124, #2126, #2128, #2130, #2140, #2143, #2145, #2146, #2147 | condizione ridondante × 17 |
| RHS=K, soglia 0.4 | #2196 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #2066 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #2072 `K <- (Ca<=0, ID<=6, Mg<=0, Na<=0.4) [RHS<=0.4]` | #2069, #2073 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #2199 `K <- (Ca<=0, ID<=3, Na<=0.2) [RHS<=0.4]` | #2080, #2082, #2087, #2091, #2093, #2094, #2095, #2097, #2098, #2107, #2113, #2119, #2142, #2151, #2166, #2170 | condizione ridondante × 16 |
| RHS=K, soglia 0.4 | #2102 `K <- (Ca<=1, Mg<=0.1, Na<=0, Si<=0.1) [RHS<=0.4]` | #2172, #2176, #2179 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.4 | #2173 `K <- (Al<=0.1, Mg<=0, Na<=0.2, Si<=0.6) [RHS<=0.4]` | #2138, #2139 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #2177 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #2180, #2189 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #2282 `K <- (Al<=0, ID<=1) [RHS<=0.3]` | #2201, #2228 | condizione ridondante × 2 |
| RHS=K, soglia 0.3 | #2210 `K <- (Al<=0, Na<=0, Si<=0.2) [RHS<=0.3]` | #2203, #2204, #2206, #2207, #2208, #2209, #2213, #2214, #2216, #2217, #2222, #2224, #2229, #2232, #2235, #2236, #2237, #2239, #2240, #2241, #2242, #2243, #2245, #2248, #2252, #2254, #2256, #2258, #2264, #2267, #2269, #2271, #2273, #2275, #2278, #2281, #2285, #2287, #2288, #2295, #2297, #2300, #2303 | condizione ridondante × 40; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #2231 `K <- (Ca<=0, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2205, #2218, #2223, #2234, #2247, #2250, #2259, #2265, #2274, #2277, #2280, #2291, #2299 | a parità di distanza, si tiene la prima nell'ordine del file × 7; condizione ridondante × 6 |
| RHS=K, soglia 0.3 | #2301 `K <- (Ca<=0, ID<=1, Na<=0.1) [RHS<=0.3]` | #2211, #2219, #2226, #2260, #2261, #2262 | condizione ridondante × 6 |
| RHS=K, soglia 0.3 | #2212 `K <- (Ca<=2, ID<=1, Mg<=0.3, Na<=0.1) [RHS<=0.3]` | #2225, #2251, #2292 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #2249 `K <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0) [RHS<=0.3]` | #2215, #2220, #2221, #2227, #2230, #2233, #2238, #2244, #2246, #2253, #2255, #2257, #2263, #2268, #2270, #2272, #2276, #2279, #2286, #2289, #2296, #2298, #2302 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.3 | #2290 `K <- (Ba<=1, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #2283, #2284, #2293, #2294 | condizione ridondante × 4 |
| RHS=K, soglia 0.2 | #2305 `K <- (Al<=0.1, ID<=4, Na<=0) [RHS<=0.2]` | #2306, #2307, #2308, #2309, #2310, #2312, #2313, #2314, #2315, #2317, #2318, #2319, #2320, #2321, #2322, #2325, #2326, #2327, #2328, #2329, #2330, #2331, #2333, #2335, #2336, #2338, #2340, #2342, #2343, #2346, #2347, #2349, #2351, #2353, #2355, #2357, #2359, #2360, #2362, #2363, #2364, #2367, #2369, #2371, #2373, #2375, #2377, #2379, #2381, #2383, #2385, #2387, #2389, #2391, #2394, #2396, #2398, #2400, #2402, #2403, #2406, #2408, #2411, #2413, #2415, #2417, #2419, #2421, #2423, #2424, #2426, #2427, #2428, #2429, #2430, #2431, #2432, #2434, #2435, #2438, #2440, #2441, #2443, #2446, #2448, #2450, #2451, #2452, #2453, #2455, #2456, #2457, #2458, #2460, #2461, #2462, #2463, #2464, #2465, #2467, #2469, #2472, #2475 | condizione ridondante × 95; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.2 | #2345 `K <- (Ca<=1, Mg<=0, Na<=0, Type<=0) [RHS<=0.2]` | #2311, #2337, #2341, #2348, #2350, #2352, #2354, #2356, #2358, #2361, #2366, #2368, #2370, #2372, #2374, #2376, #2378, #2380, #2382, #2384, #2386, #2388, #2390, #2393, #2395, #2397, #2399, #2401, #2405, #2407, #2409, #2412, #2414, #2416, #2418, #2420, #2422, #2425, #2436, #2439, #2442, #2445, #2449, #2454, #2459, #2466, #2468, #2470, #2473, #2476 | condizione ridondante × 32; a parità di distanza, si tiene la prima nell'ordine del file × 18 |
| RHS=K, soglia 0.2 | #2339 `K <- (Ba<=1, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #2316, #2332, #2365, #2447 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2323 `K <- (Ca<=1, ID<=6, Mg<=0, Na<=0.1) [RHS<=0.2]` | #2324, #2334, #2344, #2392, #2404, #2410, #2444 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.2 | #2474 `K <- (Ca<=0, ID<=6, Na<=0) [RHS<=0.2]` | #2433, #2437, #2471 | condizione ridondante × 3 |
| RHS=K, soglia 0.1 | #2477 `K <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.1]` | #2479, #2480, #2481, #2482, #2483, #2484, #2485, #2486, #2487, #2488, #2489, #2490, #2492, #2495, #2496, #2497, #2498, #2499, #2500, #2501, #2502, #2503, #2504, #2505, #2506, #2507, #2508, #2509, #2510, #2511, #2512, #2513, #2514, #2515, #2516, #2517, #2518, #2519, #2520, #2521, #2522, #2523, #2524, #2526, #2527, #2528, #2529, #2530, #2531, #2532, #2533, #2534, #2535, #2536, #2537, #2538, #2539, #2540, #2541, #2542, #2543, #2544, #2545, #2546, #2547, #2548, #2549, #2550, #2551, #2552, #2553, #2554, #2555, #2556, #2557, #2558, #2559, #2560, #2561, #2562, #2563, #2564, #2565, #2566, #2567, #2568, #2569, #2570, #2571, #2572, #2573, #2574, #2575, #2577, #2579 | condizione ridondante × 91; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.1 | #2494 `K <- (Ca<=1, ID<=4, Mg<=0, Na<=0) [RHS<=0.1]` | #2491, #2578, #2580, #2581, #2582 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.1 | #2493 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0.1) [RHS<=0.1]` | #2525, #2576 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #2583 `K <- (Al<=0, ID<=1, Na<=0) [RHS<=0]` | #2585, #2586, #2587, #2588, #2589, #2590, #2592, #2593, #2594, #2595, #2596, #2598, #2599, #2600, #2601, #2602, #2604, #2606, #2607, #2608, #2609, #2611, #2612, #2613, #2616, #2619, #2620, #2621, #2622, #2623, #2624, #2625, #2626, #2627, #2629 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0 | #2584 `K <- (Al<=0.6, ID<=1, Mg<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #2610, #2614 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0 | #2603 `K <- (Ca<=2, ID<=1, Mg<=0, Na<=0) [RHS<=0]` | #2591, #2597, #2605, #2615, #2617, #2618, #2628, #2631, #2632 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 6 | #2634 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.6) [RHS<=6]` | #2656, #2681 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #2662 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #2635, #2667, #2699 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2636 `Ca <- (Mg<=0.6, Na<=0.3) [RHS<=6]` | #2677 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2689 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #2638, #2650, #2657 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2639 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #2649 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2640 `Ca <- (Al<=0.6, K<=0.3, Si<=0.2) [RHS<=6]` | #2641, #2652 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #2642 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #2644 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2665 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #2646, #2653, #2680 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #2648 `Ca <- (Ba<=0, K<=0, Si<=0.6) [RHS<=6]` | #2660 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #2654 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #2655 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2659 `Ca <- (ID<=4, K<=0.4) [RHS<=6]` | #2690 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2686 `Ca <- (K<=0.6, Na<=0.6, Si<=0.6) [RHS<=6]` | #2668, #2676, #2678, #2683, #2684, #2692, #2696, #2700 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #2670 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.6) [RHS<=6]` | #2688 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2673 `Ca <- (Mg<=0.6, Type<=2) [RHS<=6]` | #2672 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #2685 `Ca <- (Al<=0.3, Ba<=1, K<=0.5, Si<=0.6) [RHS<=6]` | #2695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2701 `Ca <- (Al<=0, Ba<=2, Type<=0) [RHS<=5]` | #2741, #2809 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2702 `Ca <- (Al<=0.6, ID<=4, Na<=0.4) [RHS<=5]` | #2774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2703 `Ca <- (Al<=0.4, ID<=4, Na<=0.6) [RHS<=5]` | #2776 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2704 `Ca <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=5]` | #2777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2737 `Ca <- (ID<=5, Na<=0.2) [RHS<=5]` | #2705, #2775 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2752 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #2706, #2760, #2825 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2751 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #2708 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2780 `Ca <- (Mg<=0.6, Na<=0.3, Type<=2) [RHS<=5]` | #2713, #2726, #2781, #2782 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2783 `Ca <- (Al<=0.6, Mg<=0.6, Type<=1) [RHS<=5]` | #2714, #2823 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2772 `Ca <- (Al<=0.2, K<=0.5, Mg<=0.6) [RHS<=5]` | #2715, #2759, #2824 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2718 `Ca <- (Al<=0.2, K<=0.6, Si<=0) [RHS<=5]` | #2734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2719 `Ca <- (Al<=0.6, K<=0.4, Si<=0) [RHS<=5]` | #2721, #2728, #2746 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2722 `Ca <- (Al<=0.3, K<=0, Si<=0.6) [RHS<=5]` | #2773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2724 `Ca <- (Mg<=0.6, Si<=0.5, Type<=2) [RHS<=5]` | #2768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2798 `Ca <- (K<=0.6, Na<=0.6, Si<=0.2) [RHS<=5]` | #2725, #2761, #2826 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #2729 `Ca <- (Al<=0.5, K<=0.6, Na<=0.4, Si<=0.6) [RHS<=5]` | #2730, #2785, #2789 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #2731 `Ca <- (Al<=0.5, K<=0.6, Na<=0.6, Si<=0.3) [RHS<=5]` | #2786, #2790 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2732 `Ca <- (Al<=0.4, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2787, #2791 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2756 `Ca <- (K<=0.4, Na<=0) [RHS<=5]` | #2733, #2740, #2753, #2792 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #2770 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #2735, #2739 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2743 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #2771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2748 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #2805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2749 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #2811, #2812 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #2754 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #2762, #2799, #2827 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #2755 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=5]` | #2779, #2788 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #2802 `Ca <- (K<=0.6, Na<=0.4, Si<=0.4) [RHS<=5]` | #2763, #2828 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #2765 `Ca <- (Al<=0.4, ID<=6, Si<=0.5) [RHS<=5]` | #2766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2769 `Ca <- (ID<=6, K<=0.6, Mg<=0.6) [RHS<=5]` | #2797 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2784 `Ca <- (Al<=0.1, Mg<=0.6, Type<=4) [RHS<=5]` | #2803 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2796 `Ca <- (Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=5]` | #2801 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #2817 `Ca <- (Al<=0.4, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #2814, #2816 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2865 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #2831, #2871, #2911, #2941 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #2832 `Ca <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=4]` | #2873, #2908, #2917, #2943 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2833 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #2899 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2918 `Ca <- (K<=0.6, Na<=0.1, Si<=0.2) [RHS<=4]` | #2834, #2874, #2944 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #2835 `Ca <- (Al<=0, Na<=0.6, Si<=0.4) [RHS<=4]` | #2856 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2836 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.3) [RHS<=4]` | #2841, #2866 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2839 `Ca <- (Mg<=0.6, Si<=0.5, Type<=1) [RHS<=4]` | #2845, #2897, #2912, #2913, #2926 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #2876 `Ca <- (Al<=0.6, Mg<=0.6, Si<=0.1) [RHS<=4]` | #2840, #2858, #2910 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #2868 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.2) [RHS<=4]` | #2842, #2894, #2906 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2896 `Ca <- (Ba<=2, Mg<=0.4, Na<=0) [RHS<=4]` | #2844, #2853, #2916 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #2903 `Ca <- (Al<=0.1, Na<=0.6, Si<=0.4, Type<=1) [RHS<=4]` | #2846, #2877 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2921 `Ca <- (K<=0, Na<=0.6, Si<=0.5) [RHS<=4]` | #2848 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2849 `Ca <- (K<=0.4, Na<=0.6, Si<=0.5, Type<=0) [RHS<=4]` | #2850, #2879, #2880, #2923 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #2919 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #2851 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2920 `Ca <- (K<=0, Na<=0.4, Si<=0.6) [RHS<=4]` | #2852 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2854 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.3) [RHS<=4]` | #2859, #2891 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 4 | #2857 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=4]` | #2883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2862 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #2863 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2936 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=4]` | #2870, #2924, #2928, #2937 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2872 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #2915 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #2931 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=4]` | #2881, #2905, #2907, #2925 | sbilanciata × 4 |
| RHS=Ca, soglia 4 | #2884 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #2885, #2940 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #2898 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #2938 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #2945 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #2922 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2950 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #2948, #3115 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3182 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.3, Na<=0.2) [RHS<=3]` | #2949, #2951, #3077, #3113, #3116, #3159, #3184 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2953 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.2, Na<=0.2) [RHS<=3]` | #2973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2955 `Ca <- (ID<=4, Si<=0) [RHS<=3]` | #3053, #3196 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #2956 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #3197 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2957 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2959 `Ca <- (Al<=0.1, Mg<=0.6, Na<=0.6) [RHS<=3]` | #2980, #3144 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3098 `Ca <- (Ba<=0, Mg<=0.2, Na<=0.1) [RHS<=3]` | #2960, #3096 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2961 `Ca <- (ID<=4, K<=0.6, Si<=0.2) [RHS<=3]` | #3021, #3152 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2963 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #3056 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2964 `Ca <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=3]` | #3040, #3095, #3166, #3167 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #2965 `Ca <- (ID<=6, K<=0.4, Si<=0.3) [RHS<=3]` | #3037, #3092, #3162 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #2966 `Ca <- (ID<=3, K<=0.6, Si<=0.3) [RHS<=3]` | #3014, #3022, #3104, #3153 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #2967 `Ca <- (ID<=6, K<=0.5, Si<=0.2) [RHS<=3]` | #3011, #3102, #3177 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3137 `Ca <- (Mg<=0.2, Na<=0.6, Si<=0) [RHS<=3]` | #2970, #2993, #3058, #3059, #3061, #3120, #3140, #3149, #3155, #3172, #3174 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #3024 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #2972, #3186 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3200 `Ca <- (Ba<=2, Mg<=0.3, Na<=0.2, Si<=0.6) [RHS<=3]` | #2974 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3161 `Ca <- (Ba<=0, K<=0.2, Mg<=0.6, Na<=0.4) [RHS<=3]` | #2975 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3083 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=3]` | #2977, #3046, #3047, #3106, #3199 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3198 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=3]` | #2978 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2982 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Si<=0.3) [RHS<=3]` | #2979, #2983 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3143 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3) [RHS<=3]` | #2981, #3045, #3170 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3145 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #2984 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2987 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4) [RHS<=3]` | #3122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3147 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #2989 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3033 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #2990 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3101 `Ca <- (ID<=6, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=3]` | #2991, #3103, #3192 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #2992 `Ca <- (K<=0.2, Na<=0.6, Si<=0.6, Type<=0) [RHS<=3]` | #3067, #3141 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #2995 `Ca <- (K<=0.6, Na<=0.4, Si<=0.1, Type<=1) [RHS<=3]` | #2994, #3049, #3156 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2996 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #3070 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2997 `Ca <- (K<=0.6, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #3028 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #2998 `Ca <- (K<=0.6, Na<=0.6, Si<=0.1, Type<=0) [RHS<=3]` | #3121 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3002 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #2999, #3074, #3150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3000 `Ca <- (K<=0.6, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #3026, #3158 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #3001 `Ca <- (K<=0.1, Na<=0.5, Si<=0, Type<=3) [RHS<=3]` | #3175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3004 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #3127, #3130 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3087 `Ca <- (ID<=6, Mg<=0.2, Na<=0.2) [RHS<=3]` | #3007 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3010 `Ca <- (ID<=1, Na<=0.2) [RHS<=3]` | #3088 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3194 `Ca <- (ID<=5, Na<=0.4, Si<=0.5) [RHS<=3]` | #3012 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3105 `Ca <- (ID<=6, K<=0.6, Na<=0.5, Si<=0.3) [RHS<=3]` | #3013, #3179 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #3019 `Ca <- (Al<=0.1, K<=0.1, Na<=0.6, Type<=0) [RHS<=3]` | #3190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3027 `Ca <- (Al<=0.3, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3030 `Ca <- (Al<=0.3, Ba<=0, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #3064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3125 `Ca <- (Al<=0, Na<=0.6, Si<=0.4, Type<=2) [RHS<=3]` | #3032 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3034 `Ca <- (Al<=0.2, Ba<=0, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #3073 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3163 `Ca <- (Al<=0.1, ID<=6, K<=0.6, Si<=0.6) [RHS<=3]` | #3038, #3093, #3193 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #3164 `Ca <- (Al<=0.2, ID<=6, K<=0.6, Si<=0.5) [RHS<=3]` | #3039, #3094, #3165 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #3041 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.1) [RHS<=3]` | #3148, #3151, #3176 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3042 `Ca <- (K<=0.6, Mg<=0.6, Na<=0) [RHS<=3]` | #3068 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3107 `Ca <- (K<=0.6, Mg<=0.6, Si<=0.6, Type<=2) [RHS<=3]` | #3044, #3168, #3169, #3171, #3205 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3154 `Ca <- (Ba<=0, K<=0.4, Mg<=0.6, Si<=0.1) [RHS<=3]` | #3048, #3050 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3057 `Ca <- (Al<=0.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #3142 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3131 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #3065 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3124 `Ca <- (Al<=0.2, Na<=0.6, Si<=0.5, Type<=0) [RHS<=3]` | #3066 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3109 `Ca <- (K<=0, Mg<=0.6, Si<=0.6, Type<=3) [RHS<=3]` | #3069 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #3075 `Ca <- (K<=0.6, Mg<=0.2, Na<=0.6, Type<=2) [RHS<=3]` | #3078 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3183 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3076, #3082, #3114, #3117, #3181, #3185 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #3079 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #3213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3084 `Ca <- (K<=0.6, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #3110 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3180 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=3]` | #3111, #3112 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #3118 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #3157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3133 `Ca <- (Al<=0.5, Mg<=0.6, Na<=0.6, Type<=0) [RHS<=3]` | #3134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3139 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.6, Type<=1) [RHS<=3]` | #3173 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3188 `Ca <- (Al<=0.6, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #3189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3201 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.2, Si<=0.1) [RHS<=3]` | #3202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #3206 `Ca <- (Al<=0, Ba<=0, K<=0.1, Na<=0.6, Type<=3) [RHS<=3]` | #3207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3215 `Ca <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=2]` | #3307, #3536 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3216 `Ca <- (Al<=0, ID<=4, Na<=0.6) [RHS<=2]` | #3475, #3478, #3479, #3616 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3217 `Ca <- (Al<=0, ID<=6, Na<=0.1) [RHS<=2]` | #3219, #3239, #3251 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3218 `Ca <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=2]` | #3402 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3379 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.3, Na<=0.3) [RHS<=2]` | #3222, #3330, #3495, #3532 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3420 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #3223 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3422 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #3224, #3227, #3312, #3329, #3360, #3365, #3375, #3376, #3378, #3383, #3498, #3564, #3571, #3610 | condizione ridondante × 14 |
| RHS=Ca, soglia 2 | #3382 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2) [RHS<=2]` | #3225, #3334 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3514 `Ca <- (Al<=0, ID<=4, Si<=0.6) [RHS<=2]` | #3229, #3592, #3595 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3260 `Ca <- (Ba<=1, ID<=3, Si<=0) [RHS<=2]` | #3230, #3254, #3308, #3320, #3355, #3367, #3399, #3400, #3428, #3429, #3489, #3490, #3513, #3518, #3546, #3547, #3621 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #3231 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #3582 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3232 `Ca <- (Ba<=1, ID<=6, Mg<=0, Si<=0.3) [RHS<=2]` | #3255, #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3583 `Ca <- (Al<=0.5, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=2]` | #3234, #3299, #3630 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3336 `Ca <- (Al<=0.6, Na<=0.5, Si<=0, Type<=0) [RHS<=2]` | #3236, #3339, #3356, #3540, #3615 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3354 `Ca <- (Fe<=0, ID<=6, K<=0.6, Na<=0.5, Si<=0.2) [RHS<=2]` | #3237, #3318, #3391 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3543 `Ca <- (ID<=6, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #3238, #3270, #3392 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3539 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #3240 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3241 `Ca <- (Ba<=1, ID<=1, Mg<=0.6, Na<=0.3) [RHS<=2]` | #3321, #3449 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3242 `Ca <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #3450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3574 `Ca <- (Al<=0.5, K<=0, Na<=0) [RHS<=2]` | #3243 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3245 `Ca <- (Al<=0, K<=0.1, Na<=0.6, Type<=0) [RHS<=2]` | #3561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3247 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Type<=0) [RHS<=2]` | #3467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3294 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #3249, #3279 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3252 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #3250 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3445 `Ca <- (Al<=0.6, Ba<=0, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3257 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3350 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3258, #3509, #3576, #3608 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3601 `Ca <- (Ba<=0, Mg<=0.5, Si<=0, Type<=2) [RHS<=2]` | #3259, #3424, #3510, #3512, #3579 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3384 `Ca <- (Al<=0.6, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #3261, #3273, #3363, #3491, #3493, #3551 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3322 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #3263, #3310 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3264 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=3) [RHS<=2]` | #3274 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3600 `Ca <- (Ba<=1, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=2]` | #3265, #3325, #3427, #3575 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3342 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #3267, #3268, #3313, #3316, #3412, #3534, #3609, #3614 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 2 | #3397 `Ca <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.2) [RHS<=2]` | #3269 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3585 `Ca <- (Al<=0.1, ID<=6, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3271 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3548 `Ca <- (ID<=6, K<=0.6, Na<=0.2, Si<=0.3) [RHS<=2]` | #3272 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3414 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.6) [RHS<=2]` | #3275, #3306, #3441 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3505 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #3277, #3390, #3463 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3346 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3280, #3628 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3452 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=2]` | #3281, #3487 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3283 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #3286 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3456 `Ca <- (Al<=0.4, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #3284, #3457, #3488 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3603 `Ca <- (Al<=0.6, Mg<=0.1, Na<=0.6, Si<=0) [RHS<=2]` | #3287 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3290 `Ca <- (Al<=0.6, K<=0, Na<=0.4, Si<=0.4, Type<=2) [RHS<=2]` | #3288, #3484 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3460 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #3289 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3421 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #3291, #3366, #3499 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3538 `Ca <- (ID<=1, K<=0.3, Na<=0.6) [RHS<=2]` | #3295, #3368, #3405, #3520 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3430 `Ca <- (ID<=6, K<=0.6, Mg<=0.6, Na<=0.6) [RHS<=2]` | #3296, #3461 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3297 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2) [RHS<=2]` | #3476 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3298 `Ca <- (Al<=0.6, ID<=6, Mg<=0, Na<=0.6) [RHS<=2]` | #3369 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3305 `Ca <- (Al<=0.6, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #3300 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3522 `Ca <- (Al<=0.5, ID<=1, Si<=0.6) [RHS<=2]` | #3301 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3521 `Ca <- (Al<=0.1, ID<=3, Si<=0.6) [RHS<=2]` | #3302, #3506, #3593 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3304 `Ca <- (Al<=0.5, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #3323, #3500, #3544, #3594 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3311 `Ca <- (Al<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=3) [RHS<=2]` | #3314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3605 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.6) [RHS<=2]` | #3315 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3319 `Ca <- (Ba<=1, Fe<=0, ID<=2, Na<=0.6, Si<=0.2) [RHS<=2]` | #3353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3563 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.6, Type<=0) [RHS<=2]` | #3326, #3524, #3530 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #3381 `Ca <- (Al<=0.5, K<=0.4, Mg<=0.3, Na<=0.6) [RHS<=2]` | #3327, #3328, #3374, #3377, #3494, #3531 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #3380 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=2]` | #3331, #3492, #3497 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3385 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.6) [RHS<=2]` | #3332, #3335, #3496, #3533 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #3337 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #3338, #3466, #3486 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3343 `Ca <- (Al<=0.5, Na<=0.5, Si<=0, Type<=1) [RHS<=2]` | #3358, #3462 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3348 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #3435, #3443, #3553 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #3349 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=2]` | #3557 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3373 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #3364, #3472 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3581 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=2]` | #3370, #3590 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3545 `Ca <- (ID<=6, K<=0.6, Na<=0.4, Si<=0.2) [RHS<=2]` | #3372, #3407, #3620, #3623 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3393 `Ca <- (Al<=0.6, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #3618 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3394 `Ca <- (Al<=0.6, ID<=6, Na<=0.1, Si<=0.3) [RHS<=2]` | #3619 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3516 `Ca <- (Al<=0.6, ID<=2, Si<=0.2) [RHS<=2]` | #3396, #3542 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #3403 `Ca <- (Al<=0.6, ID<=2, Na<=0.2, Si<=0.5) [RHS<=2]` | #3550, #3622 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3406 `Ca <- (Al<=0.6, ID<=6, Na<=0.3, Si<=0.2) [RHS<=2]` | #3624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3409 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #3437 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3411 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #3535 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3413 `Ca <- (Ba<=1, Mg<=0.4, Na<=0.2, Si<=0) [RHS<=2]` | #3458, #3613 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #3418 `Ca <- (Al<=0.2, Mg<=0.5, Na<=0.1) [RHS<=2]` | #3611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3602 `Ca <- (Ba<=0, Mg<=0, Si<=0.3, Type<=2) [RHS<=2]` | #3425 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3560 `Ca <- (Al<=0.6, Mg<=0, Na<=0.6, Type<=0) [RHS<=2]` | #3431 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3433 `Ca <- (Al<=0.6, Ba<=2, Mg<=0.1, Na<=0.6, Si<=0.2) [RHS<=2]` | #3442 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3436 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #3554 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3438 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=2]` | #3556 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3447 `Ca <- (Al<=0.6, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #3587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3448 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #3617 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3627 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=2]` | #3471 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3626 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #3473 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3501 `Ca <- (ID<=6, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #3596 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3625 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3507, #3511, #3555 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3527 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=2]` | #3569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3528 `Ca <- (K<=0.6, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #3562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3565 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #3612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #3577 `Ca <- (Al<=0.2, Mg<=0.6, Si<=0.3, Type<=1) [RHS<=2]` | #3629 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #3586 `Ca <- (Al<=0.6, ID<=1, Mg<=0.6, Si<=0.6) [RHS<=2]` | #3589 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3631 `Ca <- (Al<=0.1, ID<=4, Na<=0) [RHS<=1]` | #3632, #3697, #3701, #3702, #3804, #3871, #4016, #4077, #4078, #4114, #4115, #4180 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #4200 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #3633, #3691, #3730, #3743, #3993 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #3635 `Ca <- (Al<=0.4, ID<=5, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=1]` | #3703, #3977 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3636 `Ca <- (Al<=0.2, ID<=6, Mg<=0.6, Na<=0.3, Si<=0.5) [RHS<=1]` | #3640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3647 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #3637, #3648, #3704, #3707, #3793, #3974 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3798 `Ca <- (Al<=0.4, ID<=3, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3638, #3802, #4162 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4000 `Ca <- (Al<=0.1, ID<=3, Na<=0.4, Si<=0.6) [RHS<=1]` | #3639, #3796 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3641 `Ca <- (Al<=0.6, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #3790, #3967 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3642 `Ca <- (Al<=0.6, ID<=6, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #3643, #3706, #3791, #3968 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3645 `Ca <- (Al<=0.4, ID<=6, Mg<=0.6, Na<=0.5, Si<=0.1) [RHS<=1]` | #3665, #3825, #3826, #3955, #3969 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3646 `Ca <- (Al<=0.6, ID<=6, Mg<=0.6, Na<=0.2, Si<=0.4) [RHS<=1]` | #3981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3803 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #3649, #3961, #3963, #3965 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #3652 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Na<=0) [RHS<=1]` | #3708, #3718, #3787, #3923, #3983, #4238 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3654 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=0.1) [RHS<=1]` | #3921 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3655 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #3750, #3879, #4254, #4255 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3656 `Ca <- (Ba<=0, ID<=3, Mg<=0, Si<=0.3) [RHS<=1]` | #3658, #3711, #3715, #4181 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4018 `Ca <- (ID<=6, K<=0.1, Si<=0) [RHS<=1]` | #3657, #3712, #3713, #4146, #4190, #4191 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3660 `Ca <- (Ba<=0, ID<=1, Mg<=0, Si<=0.6) [RHS<=1]` | #3716, #3830 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3661 `Ca <- (Al<=0.3, Ba<=0, ID<=6, Mg<=0.6, Si<=0.3) [RHS<=1]` | #3818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3662 `Ca <- (Al<=0.1, Ba<=0, ID<=6, Mg<=0.6, Si<=0.6) [RHS<=1]` | #3831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3663 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3805, #3815, #3959, #3973 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3664 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.6, Si<=0.4) [RHS<=1]` | #3678, #3816, #3952, #4194 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3821 `Ca <- (Al<=0.6, ID<=4, K<=0.6, Mg<=0.2, Si<=0.3) [RHS<=1]` | #3666, #3684, #3814, #3823, #3824, #3958, #3980 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3667 `Ca <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.1, Si<=0.3) [RHS<=1]` | #3822 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3669 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Mg<=0.6, Si<=0.4) [RHS<=1]` | #3827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3670 `Ca <- (Al<=0.6, Ba<=0, ID<=1, Mg<=0.6, Si<=0.6) [RHS<=1]` | #3833, #4195 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4024 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3674, #4031 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3951 `Ca <- (ID<=6, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #3676, #3679, #3682, #3811, #3813, #3971 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3953 `Ca <- (ID<=6, K<=0.3, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #3677, #3794 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3964 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=0.6, Si<=0.5) [RHS<=1]` | #3680, #3683, #3810, #3812, #3956, #3957, #3978 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 1 | #4081 `Ca <- (Al<=0.3, Ba<=0, ID<=3, Mg<=0.4, Na<=0.5) [RHS<=1]` | #3681, #3979, #4141 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3770 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #3686, #3721, #3771 | condizione ridondante × 1; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3759 `Ca <- (Ba<=0, K<=0, Mg<=0.6, Na<=0.3, Si<=0.6) [RHS<=1]` | #3687 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4216 `Ca <- (Al<=0.6, Ba<=1, K<=0, Mg<=0.3, Na<=0.1) [RHS<=1]` | #3688, #3689 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3996 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #3692, #3741, #4126, #4207 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4167 `Ca <- (ID<=1, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=1]` | #3693, #3749, #3976, #4127, #4214 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3695 `Ca <- (Ba<=1, ID<=1, Mg<=0.6, Na<=0.2) [RHS<=1]` | #3799, #4023, #4164 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3699 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #4026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3949 `Ca <- (ID<=6, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #3700, #3788, #3954 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3970 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #3705, #3792, #3807 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3935 `Ca <- (Al<=0, K<=0.4, Mg<=0.6, Si<=0.5) [RHS<=1]` | #3719, #4038, #4268, #4270 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3722 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3723 `Ca <- (Al<=0.3, Ba<=1, K<=0.3, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3848 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3724 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3725 `Ca <- (Al<=0.6, Ba<=1, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #3854, #4059 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #4040 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Si<=0) [RHS<=1]` | #3726, #3727, #3939, #3941, #4043, #4133 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4035 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3728, #4177, #4269 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #4003 `Ca <- (Al<=0.6, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #3731, #4168, #4170, #4262 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3732 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.1, Si<=0.6) [RHS<=1]` | #3734 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4005 `Ca <- (Al<=0.3, ID<=6, Na<=0.1, Si<=0.1) [RHS<=1]` | #3733, #4007 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3735 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3737 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4210 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Si<=0.4) [RHS<=1]` | #3738 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4019 `Ca <- (ID<=6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1]` | #3739, #3820, #4199 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4121 `Ca <- (Al<=0.1, Ba<=0, ID<=3, Si<=0.6) [RHS<=1]` | #3742, #4196 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4010 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #3747 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3752 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #3874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4266 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #3753, #3899, #4128 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #3754 `Ca <- (Ba<=1, Mg<=0.6, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #3876 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3906 `Ca <- (K<=0.6, Mg<=0.6, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #3755, #3878 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3926 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #3756, #3769, #3902, #3930, #4092, #4099, #4113, #4248 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #3795 `Ca <- (K<=0, Na<=0, Type<=0) [RHS<=1]` | #3757, #3933, #3945, #3984, #3986, #4083, #4091, #4094, #4112, #4186 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4084 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #3758 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3985 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #3761, #3834, #3844, #4068, #4229 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #3772 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #3773 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3934 `Ca <- (Al<=0.6, K<=0, Mg<=0.6, Si<=0.1) [RHS<=1]` | #3777, #4087 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3781 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.6, Type<=0) [RHS<=1]` | #3783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3990 `Ca <- (Al<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1]` | #3785 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3928 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #3786 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3797 `Ca <- (Al<=0, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=1]` | #4135 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3800 `Ca <- (Al<=0.6, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #3960, #4008, #4265 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3801 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #4028 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3806 `Ca <- (ID<=6, K<=0.4, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3817, #3819, #4193 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4082 `Ca <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #3809 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3835 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #4105 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3836 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.1) [RHS<=1]` | #4047, #4176, #4178 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #3936 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.6, Si<=0.2) [RHS<=1]` | #3837 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4226 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #3838, #3891, #4237 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3840 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #3884, #3889 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3841 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.6, Na<=0.5, Si<=0.3) [RHS<=1]` | #3885, #4107 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3843 `Ca <- (Al<=0.1, K<=0.6, Mg<=0.6, Na<=0.5, Si<=0.5) [RHS<=1]` | #3882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3845 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #4228 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3864 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #3847, #4062 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3860 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #3849, #4057 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4155 `Ca <- (K<=0.3, Mg<=0.6, Na<=0.3, Si<=0) [RHS<=1]` | #3850, #3870, #4252 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3852 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #3893, #3895, #4108 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3853 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #4058 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4041 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #3856, #3861 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3857 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.3, Si<=0.2) [RHS<=1]` | #4055, #4172 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4037 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #3858 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3859 `Ca <- (Al<=0.6, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #4061 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3862 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.2, Si<=0.5) [RHS<=1]` | #4053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3863 `Ca <- (Al<=0.2, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.5) [RHS<=1]` | #4063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3865 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.4, Si<=0.5) [RHS<=1]` | #3887 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3866 `Ca <- (Al<=0.5, K<=0.6, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #4064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3869 `Ca <- (Al<=0.4, K<=0.6, Mg<=0.6, Na<=0.4, Si<=0.1) [RHS<=1]` | #4067, #4069 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #4258 `Ca <- (Al<=0.3, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=1]` | #3873, #4051 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4246 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=1]` | #3877 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4148 `Ca <- (K<=0.1, Mg<=0.6, Na<=0, Type<=0) [RHS<=1]` | #3881, #3903, #3904, #4257 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4253 `Ca <- (Al<=0.4, Mg<=0.2, Na<=0.6, Si<=0) [RHS<=1]` | #3883, #4259 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3894 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.5) [RHS<=1]` | #3886, #3888 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3896 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=0.6, Si<=0.2) [RHS<=1]` | #4071, #4261 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #3897 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=0.6, Si<=0.6) [RHS<=1]` | #3943, #3946, #4072 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3898 `Ca <- (K<=0.2, Mg<=0.6, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3917 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3911 `Ca <- (K<=0.2, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #3900, #4275, #4276 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #3905 `Ca <- (K<=0.3, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3916 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3908 `Ca <- (K<=0, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #3907, #4147, #4279 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3909 `Ca <- (K<=0.6, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #3910, #4187, #4215 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #3912 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4171 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4154 `Ca <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3913 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3915 `Ca <- (Al<=0.3, K<=0.6, Mg<=0.6, Na<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #4174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4179 `Ca <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1]` | #3919, #4150 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #3920 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #3922, #4151 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #3931 `Ca <- (Al<=0.4, Na<=0, Si<=0.1, Type<=2) [RHS<=1]` | #4100 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #3938 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #4070 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3942 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4272 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #3950 `Ca <- (ID<=6, K<=0.6, Mg<=0.6, Na<=0.2, Si<=0.6) [RHS<=1]` | #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4144 `Ca <- (Al<=0.6, ID<=1, Si<=0.2) [RHS<=1]` | #3972, #4192 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #4020 `Ca <- (ID<=1, K<=0.6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #4076, #4166 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4021 `Ca <- (ID<=2, K<=0.6, Mg<=0.2, Na<=0.5) [RHS<=1]` | #4022, #4030, #4080 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4027 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=0.6) [RHS<=1]` | #4079, #4116, #4138, #4142 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #4039 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=0.6) [RHS<=1]` | #4046 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4240 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #4044 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4045 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.6, Na<=0.6, Si<=0.6) [RHS<=1]` | #4224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4056 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.6, Na<=0.2, Si<=0.2) [RHS<=1]` | #4173 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4073 `Ca <- (Al<=0.2, Ba<=0, ID<=6, Mg<=0.4, Na<=0.6) [RHS<=1]` | #4134 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4103 `Ca <- (Al<=0.3, Ba<=1, K<=0.2, Mg<=0.6, Si<=0.3, Type<=3) [RHS<=1]` | #4106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4183 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=0.6, Type<=1) [RHS<=1]` | #4104, #4185 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #4118 `Ca <- (ID<=1, K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #4124, #4202, #4213 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #4119 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #4163, #4209 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4143 `Ca <- (Al<=0, ID<=1, Si<=0.6) [RHS<=1]` | #4123 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #4130 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4271 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4131 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #4277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4132 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.6, Si<=0.4, Type<=0) [RHS<=1]` | #4278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4182 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=0.3, Na<=0.4, Type<=1) [RHS<=1]` | #4184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4219 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #4221 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4223 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1]` | #4227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4225 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.2) [RHS<=1]` | #4230 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #4232 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #4235 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4280 `Ca <- (Al<=0, ID<=6, Na<=0) [RHS<=0]` | #4281, #4282, #4340, #4341, #4343, #4345, #4347, #4348, #4431, #4432, #4435, #4436, #4586, #4590 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4346 `Ca <- (Ba<=1, ID<=2, Mg<=0, Na<=0.1) [RHS<=0]` | #4283, #4284, #4286, #4428, #4429 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4287 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0]` | #4450 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4656 `Ca <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0]` | #4288, #4316, #4326, #4401, #4461 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #4313 `Ca <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0) [RHS<=0]` | #4289, #4303, #4304, #4305, #4306, #4363, #4555, #4594, #4599, #4605, #4607, #4622, #4636, #4639, #4642 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #4290 `Ca <- (Al<=0.3, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #4297, #4312, #4323, #4330, #4604, #4626, #4640, #4644 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4307 `Ca <- (Al<=0.6, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #4585, #4643 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4653 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #4310 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4311 `Ca <- (Al<=0.1, ID<=6, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #4361, #4460, #4478 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4317 `Ca <- (Al<=0.1, Ba<=0, ID<=1, Mg<=0.1, Si<=0.6) [RHS<=0]` | #4482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4318 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0, Si<=0.6) [RHS<=0]` | #4491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4319 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.1, Si<=0.2) [RHS<=0]` | #4409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4637 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #4324 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4336 `Ca <- (ID<=1, K<=0.6, Mg<=0.1, Na<=0.1) [RHS<=0]` | #4349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4434 `Ca <- (Al<=0, ID<=3, Mg<=0.6, Na<=0.5) [RHS<=0]` | #4342, #4344, #4386 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #4375 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #4383, #4424 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4430 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #4377 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4600 `Ca <- (Al<=0.1, ID<=1, Mg<=0.6, Si<=0.2) [RHS<=0]` | #4403 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4662 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #4404 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4415 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #4433, #4490 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4440 `Ca <- (Al<=0.4, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #4567 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4473 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #4445, #4474, #4481, #4522, #4670 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #4608 `Ca <- (ID<=2, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0]` | #4446, #4572 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #4449 `Ca <- (Al<=0.6, ID<=3, K<=0.4, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0]` | #4448, #4577 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4452 `Ca <- (Al<=0.2, ID<=5, K<=0.5, Mg<=0.1, Na<=0.6, Si<=0.1) [RHS<=0]` | #4453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4540 `Ca <- (Al<=0.2, K<=0.1, Mg<=0.2, Na<=0.1, Si<=0.1, Type<=0) [RHS<=0]` | #4553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4606 `Ca <- (ID<=6, K<=0, Mg<=0.5, Na<=0.3, Si<=0.1) [RHS<=0]` | #4568, #4570, #4580, #4624 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #4603 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #4575 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #4633 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #4659 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #4680 `Ba <- (Type<=6) [RHS<=3]` | #4674, #4676, #4677, #4678 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #4681 `Ba <- (Al<=0.6, ID<=6, Na<=0.6) [RHS<=2]` | #4790 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4682 `Ba <- (Ca<=0, Si<=0.6) [RHS<=2]` | #4725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4684 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4754, #4783, #4788, #4793, #4812 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4686 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.6) [RHS<=2]` | #4710 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4690 `Ba <- (Al<=0.6, Mg<=0.6, Na<=0.1) [RHS<=2]` | #4702, #4745 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 2 | #4770 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #4691, #4694, #4743 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4817 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #4692, #4782 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4822 `Ba <- (Na<=0.6, Si<=0.6, Type<=0) [RHS<=2]` | #4693, #4767 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4695 `Ba <- (Al<=0.2, K<=0.6, Na<=0.6, Si<=0.6) [RHS<=2]` | #4748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4696 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #4768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4697 `Ba <- (K<=0, Mg<=0.6) [RHS<=2]` | #4741, #4763 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4787 `Ba <- (K<=0.6, Na<=0.6, Si<=0.5) [RHS<=2]` | #4698, #4758, #4789 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4703 `Ba <- (Ca<=3, Mg<=0.6, Na<=0.2) [RHS<=2]` | #4718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4704 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4) [RHS<=2]` | #4735 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4734 `Ba <- (K<=0.5, Na<=0.6, Type<=2) [RHS<=2]` | #4705 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4732 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.6) [RHS<=2]` | #4707, #4720, #4738, #4759, #4764, #4766, #4799 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4708 `Ba <- (Al<=0.6, Na<=0.4, Type<=0) [RHS<=2]` | #4746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4711 `Ba <- (K<=0.4, Si<=0.6, Type<=4) [RHS<=2]` | #4737, #4807, #4808, #4811 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #4712 `Ba <- (Al<=0.5, Si<=0.6, Type<=0) [RHS<=2]` | #4779 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4714 `Ba <- (Al<=0.2, Si<=0.1, Type<=4) [RHS<=2]` | #4727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4715 `Ba <- (Al<=0, Si<=0.6, Type<=1) [RHS<=2]` | #4728, #4751, #4795, #4798 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4716 `Ba <- (Al<=0.1, Si<=0.3, Type<=1) [RHS<=2]` | #4750 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #4786 `Ba <- (K<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #4717, #4736, #4747 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #4719 `Ba <- (K<=0.5, Mg<=0.6, Na<=0.6) [RHS<=2]` | #4781, #4809 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #4726 `Ba <- (Al<=0.6, ID<=6, Si<=0.6) [RHS<=2]` | #4765 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4739 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.6) [RHS<=2]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4800 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #4740, #4744, #4776, #4777, #4778 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #4792 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.6, Si<=0.6) [RHS<=2]` | #4742, #4755, #4780 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #4749 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #4753 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #4796 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #4761, #4772, #4773, #4774 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #4771 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #4785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4825 `Ba <- (Al<=0.6, ID<=4, Na<=0.1) [RHS<=1]` | #5030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4829 `Ba <- (Ca<=2, Mg<=0.6, Si<=0.1) [RHS<=1]` | #4889, #4925, #5024, #5070, #5072, #5089 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #4830 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.6) [RHS<=1]` | #4994, #5043 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4908 `Ba <- (Ca<=1, K<=0.3, Mg<=0.6, Na<=0.6) [RHS<=1]` | #4832, #4900 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4833 `Ba <- (Ca<=1, ID<=6, K<=0.6, Na<=0.4) [RHS<=1]` | #4842, #4922 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4839 `Ba <- (Al<=0.6, Na<=0.1, Si<=0.4) [RHS<=1]` | #5051 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4937 `Ba <- (ID<=6, K<=0.6, Na<=0.2) [RHS<=1]` | #4843 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4844 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #5023 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4845 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #4975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4846 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #5015, #5021, #5045 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4847 `Ba <- (Al<=0.6, K<=0, Si<=0.1) [RHS<=1]` | #5022, #5067 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4848 `Ba <- (Al<=0, K<=0.3, Si<=0.4) [RHS<=1]` | #4935, #5005, #5071 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4849 `Ba <- (ID<=6, K<=0.6, Si<=0.1) [RHS<=1]` | #4984 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4850 `Ba <- (ID<=6, K<=0.4, Si<=0.6) [RHS<=1]` | #4888, #4903, #5018, #5019, #5046, #5087 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4913 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #4851, #4879, #4923 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4860 `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | #4852, #4853, #4861, #4862, #4896, #4915, #4917, #4924, #4944, #4945, #4950, #4951, #4952, #4962, #4964, #4966, #5028, #5035, #5036, #5037, #5039, #5040, #5041, #5059, #5060, #5061 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ba, soglia 1 | #4874 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #4854, #4980 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4856 `Ba <- (Al<=0.6, K<=0.6, Na<=0.6, Si<=0.2) [RHS<=1]` | #4894, #4948, #4983, #5055 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4857 `Ba <- (Al<=0.6, K<=0.6, Na<=0.5, Si<=0.4) [RHS<=1]` | #4892, #4947, #4974 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4858 `Ba <- (Al<=0, K<=0.6, Na<=0.6, Si<=0.5) [RHS<=1]` | #4943, #4961, #5049 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #4970 `Ba <- (Ca<=1, Na<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4863, #4997 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #4938 `Ba <- (ID<=6, K<=0.5, Na<=0.6) [RHS<=1]` | #4864, #4920, #4978, #4979, #4981 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #4865 `Ba <- (Ca<=2, Mg<=0.6, Na<=0.2, Type<=0) [RHS<=1]` | #4996 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4866 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.4, Type<=2) [RHS<=1]` | #4867, #4899, #4906 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4868 `Ba <- (Ca<=1, Mg<=0.6, Na<=0.1, Type<=4) [RHS<=1]` | #4898 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4872 `Ba <- (ID<=4, K<=0.1) [RHS<=1]` | #5075, #5076 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4880 `Ba <- (K<=0.3, Si<=0.6, Type<=0) [RHS<=1]` | #5073 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4972 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #4886, #4897, #4960, #4973, #5034 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5058 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #4893, #4958, #4963, #5056 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4902 `Ba <- (Al<=0.6, ID<=2, Si<=0.6) [RHS<=1]` | #5031, #5082 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4990 `Ba <- (K<=0.4, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #4904, #5012, #5088 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4905 `Ba <- (ID<=6, K<=0.1, Mg<=0.6) [RHS<=1]` | #4926, #5065 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4907 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4909 `Ba <- (Al<=0, Ca<=1, Mg<=0.6) [RHS<=1]` | #5014, #5025, #5044 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #4914 `Ba <- (Ca<=1, K<=0.6, Na<=0.4, Type<=0) [RHS<=1]` | #4999 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4918 `Ba <- (Al<=0.6, ID<=2, Mg<=0.6, Na<=0.6) [RHS<=1]` | #5079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4919 `Ba <- (Al<=0.5, ID<=6, Mg<=0.6, Na<=0.5) [RHS<=1]` | #4977, #5080 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #4921 `Ba <- (Al<=0.6, ID<=4, Mg<=0.6, Na<=0.5) [RHS<=1]` | #5074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4927 `Ba <- (Ca<=4, ID<=6, K<=0) [RHS<=1]` | #5064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4928 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #5038 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4939 `Ba <- (ID<=4, K<=0.6, Na<=0.4) [RHS<=1]` | #4942, #5077, #5085 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4940 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #5084 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5052 `Ba <- (Al<=0, ID<=6) [RHS<=1]` | #4941, #5078 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #4954 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #4946, #5008, #5009 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #4956 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #5062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5057 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #4957 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4959 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #4971, #5033 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5000 `Ba <- (Al<=0.6, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #4967 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #4969 `Ba <- (Ca<=2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=1]` | #4998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #4987 `Ba <- (Al<=0.1, Mg<=0.6, Type<=0) [RHS<=1]` | #5004 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #5013 `Ba <- (Al<=0.3, Mg<=0.6, Si<=0.6, Type<=0) [RHS<=1]` | #5069 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #5027 `Ba <- (Al<=0.1, ID<=6, Mg<=0.6) [RHS<=1]` | #5063 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5092 `Ba <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0]` | #5094, #5105, #5117, #5144, #5145, #5147, #5168, #5169, #5172, #5177, #5208, #5215, #5218, #5248, #5252, #5256, #5258, #5259, #5260, #5262, #5271 | condizione ridondante × 21 |
| RHS=Ba, soglia 0 | #5107 `Ba <- (Al<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0]` | #5150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5116 `Ba <- (Al<=0.1, K<=0, Na<=0.5, Si<=0.3) [RHS<=0]` | #5197 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5243 `Ba <- (Al<=0.1, ID<=6, K<=0) [RHS<=0]` | #5123, #5141, #5142, #5152, #5272 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #5124 `Ba <- (Al<=0.1, ID<=6, K<=0.6, Na<=0.1) [RHS<=0]` | #5213 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #5245 `Ba <- (Al<=0, ID<=5, K<=0.4) [RHS<=0]` | #5127, #5219, #5240, #5266, #5268, #5269 | condizione ridondante × 6 |
| RHS=Ba, soglia 0 | #5130 `Ba <- (Al<=0, K<=0.3, Na<=0.6, Type<=0) [RHS<=0]` | #5267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #5135 `Ba <- (Al<=0.3, ID<=6, K<=0.6, Na<=0.6, Si<=0.1) [RHS<=0]` | #5137, #5146, #5167, #5207, #5209 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ba, soglia 0 | #5156 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #5157, #5182, #5183 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #5173 `Ba <- (Al<=0, Ca<=1, K<=0.3, Mg<=0.6) [RHS<=0]` | #5199 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #5284 `Fe <- (Type<=6) [RHS<=1]` | #5278, #5280, #5281, #5282 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5432 `Fe <- (Ca<=2, ID<=4, Na<=0.6) [RHS<=0]` | #5286, #5289 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5359 `Fe <- (ID<=5, K<=0.6, Na<=0.3) [RHS<=0]` | #5288, #5431 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5290 `Fe <- (Ca<=0, Si<=0.1) [RHS<=0]` | #5344, #5362, #5366, #5370, #5388 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #5433 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #5291, #5371, #5386 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5292 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #5293 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5297 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #5350, #5437 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5298 `Fe <- (K<=0.1, Type<=1) [RHS<=0]` | #5308 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5300 `Fe <- (Mg<=0.1, Na<=0.6) [RHS<=0]` | #5372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5301 `Fe <- (Mg<=0.6, Na<=0) [RHS<=0]` | #5367, #5387, #5435 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5317 `Fe <- (Al<=0.5, Si<=0.1, Type<=2) [RHS<=0]` | #5302, #5332, #5338, #5395 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5396 `Fe <- (Ca<=2, Si<=0.4, Type<=0) [RHS<=0]` | #5303, #5316 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5333 `Fe <- (Al<=0.4, ID<=6, Si<=0.6) [RHS<=0]` | #5304, #5347, #5360, #5365, #5376, #5377, #5383, #5407 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5399 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #5305, #5398 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5306 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5307 `Fe <- (Al<=0.2, Ca<=1, Na<=0.6) [RHS<=0]` | #5312 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5329 `Fe <- (Al<=0.2, Ca<=1, Si<=0.5) [RHS<=0]` | #5313, #5336, #5361 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5330 `Fe <- (Al<=0.3, Ca<=2, Si<=0.4) [RHS<=0]` | #5314, #5337 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5315 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #5331 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5320 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #5321 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5423 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #5322, #5405 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #5323 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #5404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5327 `Fe <- (K<=0.1, Mg<=0.6, Na<=0.6) [RHS<=0]` | #5345 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5346 `Fe <- (ID<=6, Mg<=0.6, Si<=0.1) [RHS<=0]` | #5334, #5380 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5339 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #5374, #5378 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5408 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #5340, #5353, #5422 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #5393 `Fe <- (Al<=0.5, ID<=6, Mg<=0.5) [RHS<=0]` | #5341, #5348, #5392, #5394 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #5373 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #5343, #5364, #5382, #5391, #5425 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #5349 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #5381 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5351 `Fe <- (Al<=0.5, Mg<=0.1) [RHS<=0]` | #5406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5409 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #5352, #5421 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #5411 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #5358 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #5390 `Fe <- (Mg<=0.6, Na<=0.6, Si<=0.4) [RHS<=0]` | #5368, #5369, #5385 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #5375 `Fe <- (Ca<=2, ID<=4, K<=0.6) [RHS<=0]` | #5379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5397 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #5416 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #5400 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #5417 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #5446 `Type <- (Fe<=6) [RHS<=6]` | #5442, #5445, #5447 | sbilanciata × 3 |
| RHS=Type, soglia 5 | #5451 `Type <- (K<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #5449, #5457, #5459, #5462 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #5456 `Type <- (Ba<=1, Na<=0.1, Si<=0.1) [RHS<=5]` | #5463 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 4 | #5471 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #5465, #5473, #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #5546 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #5492, #5494, #5500, #5505, #5515, #5516, #5517, #5530, #5535, #5536, #5537, #5539, #5540, #5547 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5553 `Type <- (Al<=0.6, ID<=3, Na<=0.6) [RHS<=1]` | #5558, #5585, #5591, #5595 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #5554 `Type <- (Al<=0.2, ID<=6, Na<=0.6) [RHS<=1]` | #5587 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #5559 `Type <- (ID<=6, K<=0.6, Na<=0.5) [RHS<=1]` | #5555, #5592, #5596 | sbilanciata × 3 |
| RHS=Type, soglia 1 | #5582 `Type <- (Al<=0.5, ID<=3) [RHS<=1]` | #5556 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5570 `Type <- (ID<=6, K<=0.2, Si<=0.4) [RHS<=1]` | #5560, #5586, #5594 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5578 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #5571 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #5573 `Type <- (Ca<=2, ID<=1) [RHS<=1]` | #5579 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5603 `Type <- (Al<=0.6, ID<=1, Na<=0.6) [RHS<=0]` | #5599, #5616, #5644, #5697, #5721, #5732, #5747 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5748 `Type <- (Ca<=1, ID<=2, Na<=0.4) [RHS<=0]` | #5600, #5617 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #5602 `Type <- (ID<=2, Mg<=0.6, Na<=0.2) [RHS<=0]` | #5621, #5634, #5751 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5606 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #5619, #5627, #5630, #5650, #5653, #5749, #5758 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Type, soglia 0 | #5672 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #5607, #5620, #5750 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5645 `Type <- (ID<=6, K<=0, Si<=0) [RHS<=0]` | #5608, #5609, #5614, #5689, #5693, #5700, #5701, #5707, #5709, #5714, #5744 | condizione ridondante × 11 |
| RHS=Type, soglia 0 | #5624 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #5610, #5612, #5660, #5663, #5691, #5708, #5745 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Type, soglia 0 | #5673 `Type <- (ID<=5, K<=0.4, Mg<=0, Si<=0.2) [RHS<=0]` | #5611 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5724 `Type <- (Ca<=1, ID<=4, K<=0.4, Mg<=0) [RHS<=0]` | #5613, #5659, #5736, #5742 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Type, soglia 0 | #5615 `Type <- (ID<=6, K<=0.3, Na<=0) [RHS<=0]` | #5622, #5631, #5641, #5760 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #5618 `Type <- (ID<=2, K<=0, Na<=0.6) [RHS<=0]` | #5643, #5726, #5739 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5681 `Type <- (ID<=1, Na<=0.6, Si<=0.6) [RHS<=0]` | #5623, #5703 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5628 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #5637, #5651, #5753 | sbilanciata × 3 |
| RHS=Type, soglia 0 | #5629 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.6) [RHS<=0]` | #5642, #5652, #5690, #5754 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5678 `Type <- (ID<=3, Na<=0.2, Si<=0.6) [RHS<=0]` | #5636, #5638, #5755, #5756, #5757, #5759 | condizione ridondante × 6 |
| RHS=Type, soglia 0 | #5646 `Type <- (ID<=3, K<=0.3, Si<=0) [RHS<=0]` | #5640, #5658, #5661, #5676, #5685, #5686, #5687, #5688, #5717, #5719, #5728, #5729, #5730 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #5647 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.6) [RHS<=0]` | #5722, #5733, #5735 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Type, soglia 0 | #5648 `Type <- (ID<=5, K<=0, Mg<=0.3, Na<=0.2) [RHS<=0]` | #5711 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5734 `Type <- (Al<=0.6, ID<=5, K<=0, Mg<=0.1) [RHS<=0]` | #5649, #5723 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #5740 `Type <- (Al<=0.6, ID<=6, K<=0, Mg<=0) [RHS<=0]` | #5654, #5725 | sbilanciata × 2 |
| RHS=Type, soglia 0 | #5655 `Type <- (ID<=3, K<=0.4, Mg<=0, Na<=0.6) [RHS<=0]` | #5677, #5761 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #5680 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #5657, #5662 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5679 `Type <- (ID<=5, Na<=0.1, Si<=0.6) [RHS<=0]` | #5670 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5675 `Type <- (ID<=6, K<=0, Mg<=0, Si<=0.2) [RHS<=0]` | #5702 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #5738 `Type <- (Al<=0.2, ID<=6, K<=0, Mg<=0.2) [RHS<=0]` | #5692, #5712 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #5720 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #5741 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Fe, soglia RHS=1) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 5276 | `Fe <- (Al<=0.6) [RHS<=1]` | 1457 |
| 5282 | `Fe <- (Ba<=6) [RHS<=1]` | 2211 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 74.12%; il minimo è 74.12%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 5763 a 3078 regole riduce il termine quadratico di circa **3.5 volte** ((5763/3078)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 1655 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_5/soglia_6/rfd_potate_glass_86_5_soglia_6.csv`
