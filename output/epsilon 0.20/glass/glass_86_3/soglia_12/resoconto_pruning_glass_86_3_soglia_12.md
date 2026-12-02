# Potatura semantica delle RFD — glass_86_3, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_glass.csv`
- Dataset: `glass_86_3.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 18747 |
| RFD dopo il pruning | 9562 |
| RFD rimosse | 9185 |
| Riduzione | 49.0% |
| Gruppi (RHS, soglia RHS) | 91 |
| Cluster totali | 9562 |
| Cluster con più di una RFD | 2779 |
| Cluster da una sola RFD | 6783 |
| RFD con donor set vuoto (non fuse) | 5361 |
| Stima del fattore quadratico (iniziali/finali)^2 | 3.84x |

## Lettura del risultato

La riduzione è 49.0% (9185 regole su 18747). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 2779 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 4 regole; rappresentante scelta: #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 16614 | `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | 3 | 691 | 0.2698 | 0.0000 | **rappresentante** |
| 16715 | `Ba <- (K<=0.9, Na<=0.7, Si<=0.5, Type<=5) [RHS<=2]` | 4 | 682 | 0.2718 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #16715 ha 4 attributi LHS contro 3 di #16614, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=Ba, soglia RHS=1. Cluster di 94 regole; rappresentante scelta: #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 17278 | `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | 3 | 5 | 0.0000 | 0.0000 | **rappresentante** |
| 17325 | `Ba <- (Al<=0.4, Ca<=0, Na<=0.6) [RHS<=1]` | 3 | 8 | 3.8988 | 0.0000 | sbilanciata (somma distanze 3.8988 contro 0.0000) |
| 17520 | `Ba <- (Ca<=0, Si<=0.5, Type<=3) [RHS<=1]` | 3 | 6 | 11.2857 | 0.0000 | sbilanciata (somma distanze 11.2857 contro 0.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #17278 ha la somma di distanze minima (0.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #17520 (11.2857). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 1.2 | #15 `Na <- (Ba<=2, ID<=1, Mg<=0, Si<=1) [RHS<=1.2]` | #13, #49, #107, #119, #182, #229 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #85 `Na <- (Al<=0.1, ID<=3, Si<=0.2) [RHS<=1.2]` | #14, #16 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #145 `Na <- (Ca<=0, ID<=1, K<=0.1) [RHS<=1.2]` | #20, #91, #162, #227, #228, #248 | condizione ridondante × 6 |
| RHS=Na, soglia 1.2 | #232 `Na <- (Al<=0.1, ID<=3, K<=0, Si<=1.2) [RHS<=1.2]` | #22, #43, #63, #112 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #23 `Na <- (Al<=0.2, Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #70 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #146 `Na <- (Ca<=1, ID<=3, K<=0) [RHS<=1.2]` | #24, #29, #32, #94, #108, #120, #170, #202, #207 | condizione ridondante × 9 |
| RHS=Na, soglia 1.2 | #95 `Na <- (Ca<=1, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #25, #31, #123 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #65 `Na <- (Ca<=1, ID<=12, K<=0, Mg<=0, Si<=0.7) [RHS<=1.2]` | #26, #27, #59, #78, #82 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #34 `Na <- (ID<=3, K<=0.1, Si<=0.3, Type<=0) [RHS<=1.2]` | #28, #114, #118, #130, #235 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #176 `Na <- (Ca<=2, ID<=1, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #30, #206, #260, #281 | condizione ridondante × 4 |
| RHS=Na, soglia 1.2 | #33 `Na <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1.2]` | #46, #234, #277 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #35 `Na <- (ID<=3, K<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #50, #79, #109, #121, #135, #177, #201 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Na, soglia 1.2 | #36 `Na <- (ID<=3, K<=0.4, Si<=0.2, Type<=0) [RHS<=1.2]` | #131, #238 | sbilanciata × 2 |
| RHS=Na, soglia 1.2 | #37 `Na <- (ID<=5, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #116, #134, #246 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #38 `Na <- (ID<=9, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.2]` | #41, #55, #122, #128, #278 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #39 `Na <- (ID<=1, K<=0.1, Si<=1, Type<=0) [RHS<=1.2]` | #132, #243 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #51 `Na <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1.2]` | #42, #80, #110, #175 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #52 `Na <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1.2]` | #45, #93, #115, #133, #236, #242 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #245 `Na <- (Al<=0.7, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.2]` | #47, #113, #117 | condizione ridondante × 3 |
| RHS=Na, soglia 1.2 | #97 `Na <- (ID<=11, Mg<=0, Si<=0.2) [RHS<=1.2]` | #48 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #58 `Na <- (Ca<=1, ID<=3, K<=0.3, Mg<=1.2, Si<=1) [RHS<=1.2]` | #62 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #129 `Na <- (Ca<=1, ID<=2, K<=0.1, Si<=1) [RHS<=1.2]` | #61 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #148 `Na <- (K<=0, Mg<=0.5, Si<=0.1, Type<=0) [RHS<=1.2]` | #64, #159, #183 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #173 `Na <- (Ca<=1, ID<=2, Mg<=0.1, Si<=0.7) [RHS<=1.2]` | #66, #106, #127, #212, #240, #256 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #111 `Na <- (Al<=0.2, ID<=12, K<=0, Mg<=0, Si<=1.1) [RHS<=1.2]` | #71, #203 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #104 `Na <- (Al<=0.8, ID<=12, K<=0, Mg<=0, Si<=0.6) [RHS<=1.2]` | #83 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #86 `Na <- (Al<=0.8, ID<=2, Si<=0.2) [RHS<=1.2]` | #152, #216, #221 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #100 `Na <- (Ca<=1, K<=0, Si<=0.1, Type<=1) [RHS<=1.2]` | #90, #197, #199, #276, #290 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #92 `Na <- (Ca<=2, ID<=1, K<=0, Mg<=1.2) [RHS<=1.2]` | #231, #258 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #172 `Na <- (Ca<=1, ID<=2, Mg<=1.2, Si<=0.6) [RHS<=1.2]` | #126, #200, #210, #259, #280 | condizione ridondante × 5 |
| RHS=Na, soglia 1.2 | #225 `Na <- (Al<=0.8, ID<=1, Mg<=1.2, Si<=1) [RHS<=1.2]` | #141, #282 | condizione ridondante × 2 |
| RHS=Na, soglia 1.2 | #147 `Na <- (K<=0, Mg<=0, Si<=0.6, Type<=0) [RHS<=1.2]` | #155, #158, #287 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Na, soglia 1.2 | #150 `Na <- (K<=0, Mg<=0, Si<=0.2, Type<=4) [RHS<=1.2]` | #161, #178 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 1.2 | #163 `Na <- (Al<=0.2, Mg<=0, Si<=0.4, Type<=0) [RHS<=1.2]` | #218 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #164 `Na <- (Al<=0.4, Mg<=0, Si<=0.2, Type<=0) [RHS<=1.2]` | #219 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #167 `Na <- (Al<=0.1, Mg<=0, Si<=0.5, Type<=0) [RHS<=1.2]` | #223 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.2 | #224 `Na <- (Al<=0.7, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=1.2]` | #209 | condizione ridondante × 1 |
| RHS=Na, soglia 1.2 | #261 `Na <- (Ba<=2, ID<=1, Mg<=0.1, Si<=0.7, Type<=0) [RHS<=1.2]` | #293 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #401 `Na <- (ID<=12, Mg<=0, Si<=0.1) [RHS<=1.1]` | #294, #346 | condizione ridondante × 2 |
| RHS=Na, soglia 1.1 | #343 `Na <- (ID<=9, K<=0.3, Si<=0.1, Type<=0) [RHS<=1.1]` | #295, #305, #344, #356, #399 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #364 `Na <- (K<=0, Si<=0.1, Type<=0) [RHS<=1.1]` | #297, #307, #325, #349, #375 | condizione ridondante × 5 |
| RHS=Na, soglia 1.1 | #317 `Na <- (Ca<=2, ID<=1, K<=0) [RHS<=1.1]` | #298, #300, #341, #358, #360, #363, #372, #374, #380, #383, #384, #393 | condizione ridondante × 12 |
| RHS=Na, soglia 1.1 | #377 `Na <- (Al<=0.5, ID<=9, K<=0.3, Si<=0.1) [RHS<=1.1]` | #299, #355, #381 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #309 `Na <- (Ca<=2, ID<=4, K<=0.3, Si<=0.1) [RHS<=1.1]` | #378 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #327 `Na <- (Al<=0.3, Mg<=1.2, Si<=0, Type<=0) [RHS<=1.1]` | #329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #376 `Na <- (Al<=0.4, ID<=9, K<=0.4, Si<=0.1) [RHS<=1.1]` | #354 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #389 `Na <- (Al<=0.9, ID<=8, Si<=0) [RHS<=1.1]` | #362, #402 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #395 `Na <- (Al<=0.4, K<=0.1, Si<=0.1, Type<=0) [RHS<=1.1]` | #367 | condizione ridondante × 1 |
| RHS=Na, soglia 1.1 | #368 `Na <- (Al<=0.3, Ca<=2, K<=0.4, Si<=0.1, Type<=0) [RHS<=1.1]` | #403 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1.1 | #371 `Na <- (Al<=0.4, Ca<=4, K<=0.2, Si<=0.1, Type<=0) [RHS<=1.1]` | #404, #405 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Na, soglia 1.1 | #373 `Na <- (Al<=0.5, ID<=12, K<=0.1, Si<=0.1) [RHS<=1.1]` | #379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #419 `Na <- (Ca<=1, ID<=8, K<=0, Si<=0.1) [RHS<=1]` | #410, #412, #414, #415, #416, #420, #427, #431, #437, #440, #441, #444, #450, #454 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Na, soglia 1 | #448 `Na <- (Al<=0.2, ID<=12, K<=0.1, Si<=0.1) [RHS<=1]` | #411, #418, #432, #434, #453 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #447 `Na <- (Al<=0.5, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #417, #435 | condizione ridondante × 2 |
| RHS=Na, soglia 1 | #421 `Na <- (Ca<=1, ID<=7, K<=0.2, Si<=0.1) [RHS<=1]` | #430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #442 `Na <- (Al<=0.2, ID<=12, Mg<=0, Si<=0.1) [RHS<=1]` | #446, #451 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 1 | #455 `Na <- (Al<=0.5, ID<=8, Si<=0) [RHS<=1]` | #443 | condizione ridondante × 1 |
| RHS=Na, soglia 0.9 | #482 `Na <- (ID<=7, K<=0, Mg<=0, Si<=0.1) [RHS<=0.9]` | #463, #464, #465, #466, #470, #489, #490, #515, #516 | condizione ridondante × 9 |
| RHS=Na, soglia 0.9 | #469 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #474, #496 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.8 | #518 `Na <- (Al<=0.8, ID<=5, K<=0, Mg<=1.2, Si<=0.1) [RHS<=0.8]` | #519 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.6 | #599 `Na <- (Al<=0.3, ID<=8, K<=0, Mg<=0, Si<=0.1) [RHS<=0.6]` | #600, #603 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #709 `Mg <- (Al<=0, Ca<=1, K<=0.3, Na<=1, Type<=0) [RHS<=1.2]` | #707, #748, #753, #754 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Mg, soglia 1.2 | #725 `Mg <- (Al<=0.1, Ca<=0, Na<=1, Si<=0.3) [RHS<=1.2]` | #710, #726, #727, #741, #744, #745, #746, #747, #775, #780 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1.2 | #712 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.2]` | #755, #756, #757, #758, #759, #788, #793, #794, #797, #798 | condizione ridondante × 10 |
| RHS=Mg, soglia 1.2 | #802 `Mg <- (Al<=0.1, Ca<=0, K<=0.3, Na<=0.4) [RHS<=1.2]` | #713 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #724 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.9) [RHS<=1.2]` | #714, #729, #731 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.2 | #715 `Mg <- (Al<=0.4, Ba<=0, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1.2]` | #742, #795 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1.2 | #723 `Mg <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0, Type<=2) [RHS<=1.2]` | #776, #784 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #733 `Mg <- (Al<=0.9, Ca<=0, K<=0.1, Na<=0.4, Si<=0.2) [RHS<=1.2]` | #735, #739, #752, #779, #792, #799, #805 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.2 | #749 `Mg <- (Al<=0.2, Ca<=1, Na<=0.6, Si<=0, Type<=2) [RHS<=1.2]` | #783, #787 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #750 `Mg <- (Ca<=1, K<=0.1, Na<=0.3, Si<=0, Type<=2) [RHS<=1.2]` | #769, #778 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.2 | #766 `Mg <- (Al<=0.8, Ca<=1, K<=0.2, Na<=0.4, Si<=0, Type<=2) [RHS<=1.2]` | #767, #768, #773 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.2 | #781 `Mg <- (Al<=0, Ba<=0, Ca<=1, K<=0.1, Si<=0.5, Type<=0) [RHS<=1.2]` | #785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.2 | #804 `Mg <- (Al<=0, Ba<=0, Ca<=1, Si<=0.5, Type<=0) [RHS<=1.2]` | #786 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #811 `Mg <- (Al<=0.8, Ba<=0, Ca<=0, Na<=0.4, Si<=0.5, Type<=0) [RHS<=1.1]` | #813, #814, #872 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.1 | #819 `Mg <- (Al<=0, Na<=0, Type<=2) [RHS<=1.1]` | #886 | condizione ridondante × 1 |
| RHS=Mg, soglia 1.1 | #822 `Mg <- (Al<=0.1, Ca<=0, Na<=0.8, Si<=0.4) [RHS<=1.1]` | #823, #842, #848, #849, #850, #853, #854, #855, #856, #865, #866, #890, #904, #905 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1.1 | #824 `Mg <- (Al<=0.2, Ca<=0, Na<=0.4, Si<=0.5) [RHS<=1.1]` | #836, #837, #839, #873 | condizione ridondante × 4 |
| RHS=Mg, soglia 1.1 | #858 `Mg <- (Al<=0.3, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1.1]` | #831, #857 | condizione ridondante × 2 |
| RHS=Mg, soglia 1.1 | #902 `Mg <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=1.1]` | #833, #863, #867 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #876 `Mg <- (ID<=2, K<=0.3, Si<=0.1) [RHS<=1.1]` | #840, #892 | sbilanciata × 2 |
| RHS=Mg, soglia 1.1 | #851 `Mg <- (Al<=0.2, Ca<=0, Na<=0.3, Si<=0.9, Type<=4) [RHS<=1.1]` | #911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1.1 | #859 `Mg <- (Al<=0.7, ID<=2, Na<=0.8, Si<=0.2) [RHS<=1.1]` | #860, #906 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 1.1 | #869 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.1, Na<=0.3, Type<=4) [RHS<=1.1]` | #879, #881, #883 | condizione ridondante × 3 |
| RHS=Mg, soglia 1.1 | #870 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.1, Na<=0.5, Type<=4) [RHS<=1.1]` | #878 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #919 `Mg <- (Al<=0.1, ID<=1, Na<=0.9) [RHS<=1]` | #946 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #920 `Mg <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #1098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1104 `Mg <- (Ca<=1, Na<=0.3, Si<=0, Type<=0) [RHS<=1]` | #922, #923, #986, #991, #1072 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #1103 `Mg <- (Ca<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #924, #925, #989, #990, #1062 | condizione ridondante × 5 |
| RHS=Mg, soglia 1 | #965 `Mg <- (Al<=0, Ca<=2, K<=0.4, Na<=0.6, Si<=0.1) [RHS<=1]` | #927, #969, #974, #985, #1073, #1101, #1102, #1115 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #928 `Mg <- (Al<=0.4, Ca<=0, Fe<=0, Na<=0) [RHS<=1]` | #931, #934, #947, #949, #953, #975, #978, #993, #1005, #1007, #1043, #1047, #1052, #1057, #1059, #1075, #1092, #1105, #1110 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Mg, soglia 1 | #1030 `Mg <- (Al<=0, K<=0.1, Na<=1, Si<=0.1) [RHS<=1]` | #929, #945 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #930 `Mg <- (Al<=0.2, Ca<=0, K<=0.1, Na<=0.4, Type<=4) [RHS<=1]` | #967, #1055, #1056, #1079 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #936 `Mg <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.2, Type<=4) [RHS<=1]` | #938, #977, #981, #1010, #1011, #1026, #1027, #1028, #1045, #1046, #1048, #1051, #1060 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 1 | #948 `Mg <- (Al<=0.2, Ca<=0, Na<=0.8, Si<=0.1) [RHS<=1]` | #937, #950, #966, #976, #988, #1003, #1006, #1008, #1044, #1050, #1054, #1058, #1065, #1099, #1107 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 1 | #942 `Mg <- (Al<=0.2, K<=0, Na<=0.1, Type<=0) [RHS<=1]` | #944 | condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #1037 `Mg <- (Al<=0.4, ID<=2, K<=0.1, Na<=0.5) [RHS<=1]` | #943, #1063 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #952 `Mg <- (Al<=0, Ca<=2, Na<=0.3, Si<=0.1) [RHS<=1]` | #963, #992 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 1 | #994 `Mg <- (Al<=0, ID<=3) [RHS<=1]` | #996, #1039, #1066 | condizione ridondante × 3 |
| RHS=Mg, soglia 1 | #997 `Mg <- (Al<=0.6, Ca<=4, ID<=1, Na<=0.7) [RHS<=1]` | #1001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1095 `Mg <- (ID<=2, K<=0.3, Na<=0.1) [RHS<=1]` | #998, #1014 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #1000 `Mg <- (Al<=0.2, Ca<=4, ID<=2, Na<=0.2) [RHS<=1]` | #1033 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1094 `Mg <- (ID<=1, K<=0.3, Na<=0.7) [RHS<=1]` | #1013, #1064 | condizione ridondante × 2 |
| RHS=Mg, soglia 1 | #1017 `Mg <- (Al<=0.2, Ba<=0, Ca<=0, K<=0.1, Na<=0.8, Type<=3) [RHS<=1]` | #1021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 1 | #1078 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.6) [RHS<=1]` | #1025, #1080 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1289 `Mg <- (Al<=0, Ba<=0, Ca<=2, Si<=0.2, Type<=0) [RHS<=0.9]` | #1125, #1160, #1166, #1375 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1153 `Mg <- (Al<=0.2, Ca<=0, Na<=0) [RHS<=0.9]` | #1129, #1135, #1136, #1138, #1161, #1162, #1195, #1246, #1275, #1280, #1283, #1320, #1349, #1351, #1353, #1355, #1357, #1362, #1366, #1367, #1370, #1373, #1378, #1410, #1411, #1416, #1418, #1419 | condizione ridondante × 28 |
| RHS=Mg, soglia 0.9 | #1132 `Mg <- (Al<=0, Ba<=0, K<=0.1, Si<=0.2, Type<=0) [RHS<=0.9]` | #1232 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1133 `Mg <- (Al<=0.1, Ba<=0, K<=0.1, Si<=0, Type<=0) [RHS<=0.9]` | #1233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1345 `Mg <- (Al<=0, Na<=0.2, Si<=0.2, Type<=0) [RHS<=0.9]` | #1134, #1376, #1379, #1382 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #1137 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #1139 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1141 `Mg <- (Al<=0.5, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.4, Type<=0) [RHS<=0.9]` | #1142, #1144 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1356 `Mg <- (Al<=0.3, Ca<=0, K<=0.3, Na<=0.6, Si<=0.2) [RHS<=0.9]` | #1143, #1159, #1412 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1248 `Mg <- (Al<=0.3, Ba<=0, Ca<=0, K<=0.3, Na<=0.6, Si<=0.4) [RHS<=0.9]` | #1145, #1251 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1371 `Mg <- (Al<=0.6, Ca<=0, K<=0.3, Na<=0.2, Si<=0.4) [RHS<=0.9]` | #1146, #1163, #1252, #1254, #1260, #1262, #1425 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1155 `Mg <- (Al<=0.3, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #1192 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1413 `Mg <- (Ca<=1, K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.9]` | #1169, #1241, #1414 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1176 `Mg <- (Al<=0.4, Ca<=1, ID<=12, K<=0.1, Na<=0.2, Si<=0.3) [RHS<=0.9]` | #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1184 `Mg <- (Al<=0.1, K<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #1237, #1415 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1189 `Mg <- (Al<=0, Ca<=1, ID<=12, K<=0.3, Na<=1.2) [RHS<=0.9]` | #1190, #1304 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1204 `Mg <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.4, Si<=0.9) [RHS<=0.9]` | #1207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1403 `Mg <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=0.9]` | #1215, #1311 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #1217 `Mg <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1319, #1423 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #1219 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #1220 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1224 `Mg <- (Al<=0, ID<=9, Si<=0.1) [RHS<=0.9]` | #1276, #1277, #1393, #1394, #1401, #1402, #1422 | condizione ridondante × 7 |
| RHS=Mg, soglia 0.9 | #1234 `Mg <- (Al<=0.1, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #1239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1350 `Mg <- (Al<=0.2, Ca<=0, K<=0.3, Na<=0.4, Si<=0.4) [RHS<=0.9]` | #1249 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1309 `Mg <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.2, Si<=0.1) [RHS<=0.9]` | #1270, #1318, #1424 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1308 `Mg <- (Al<=0.6, Ca<=1, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0.9]` | #1271, #1314 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1279 `Mg <- (Al<=0, Ca<=2, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #1347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1300 `Mg <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1325 `Mg <- (Ca<=1, ID<=4, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #1301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #1316 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #1317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1324 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #1339 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #1399 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #1400 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1570 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1444, #1566, #1575, #1655 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1465 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #1484 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1506 `Mg <- (Fe<=0, ID<=1, Na<=0.9, Si<=0.4) [RHS<=0.8]` | #1467, #1507 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1636 `Mg <- (Ca<=0, Na<=0, Si<=0.1) [RHS<=0.8]` | #1483, #1504, #1548, #1551, #1554, #1567, #1568, #1603, #1607, #1609, #1610, #1614, #1615, #1618, #1638, #1640 | condizione ridondante × 16 |
| RHS=Mg, soglia 0.8 | #1520 `Mg <- (Al<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #1490, #1542, #1565, #1635, #1658 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1591 `Mg <- (ID<=2, K<=0, Na<=0.8, Si<=0.3) [RHS<=0.8]` | #1511 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #1590 `Mg <- (ID<=1, K<=0.3, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #1518, #1596, #1653, #1654 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1599 `Mg <- (Al<=0.4, Na<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #1532, #1624 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #1639 `Mg <- (Ca<=1, K<=0.3, Na<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #1643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #1650 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #1657 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1672 `Mg <- (ID<=2, K<=0.1, Si<=0.1) [RHS<=0.7]` | #1717, #1787 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1726 `Mg <- (Al<=0.2, Ca<=0, Na<=0.1, Si<=0.2) [RHS<=0.7]` | #1684, #1728, #1760, #1767, #1768 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1744 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #1711, #1784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1713 `Mg <- (Al<=0, ID<=4, Si<=0.7) [RHS<=0.7]` | #1716 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1779 `Mg <- (Al<=0.7, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #1740, #1755 | sbilanciata × 2 |
| RHS=Mg, soglia 0.7 | #1758 `Mg <- (Ca<=1, ID<=2, Si<=0.1) [RHS<=0.7]` | #1748 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #1769 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #1771 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1772 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #1782 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #1781 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #1783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #1805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #1830 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.6 | #1842 `Mg <- (Al<=0.2, Ca<=0, Na<=0, Si<=0.3) [RHS<=0.6]` | #1813, #1873 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.5 | #1896 `Mg <- (Ca<=1, ID<=2, K<=0.2, Na<=0.1) [RHS<=0.5]` | #2044 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1903 `Mg <- (Al<=0.3, ID<=5, K<=0, Na<=0.1) [RHS<=0.5]` | #1905 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2041 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #1935, #1946, #2052 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2055 `Mg <- (Al<=0.3, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #1947 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #1997 `Mg <- (Ca<=1, ID<=2, Na<=0.1, Si<=1.1) [RHS<=0.5]` | #2017 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #2051 `Mg <- (ID<=2, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #2003 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.4 | #2086 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #2119 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #2093 `Mg <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.4]` | #2112 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2154 `Mg <- (ID<=1, K<=0.3, Si<=0.1) [RHS<=0.3]` | #2132, #2191 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.3 | #2151 `Mg <- (Ca<=1, ID<=3, Na<=0.1, Si<=0.1) [RHS<=0.3]` | #2213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2157 `Mg <- (ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.3]` | #2196 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2160 `Mg <- (ID<=2, K<=0.4, Na<=0.1, Si<=0.3) [RHS<=0.3]` | #2170, #2171, #2189, #2211 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #2205 `Mg <- (Al<=0.2, ID<=1, Si<=0.2) [RHS<=0.3]` | #2193 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #2215 `Mg <- (Al<=0.3, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.3]` | #2197, #2216 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.3 | #2198 `Mg <- (Al<=0.1, ID<=2, K<=0.4, Na<=0.8, Si<=0.3) [RHS<=0.3]` | #2208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.2 | #2232 `Mg <- (Al<=0.5, Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.3) [RHS<=0.2]` | #2233, #2234, #2259 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.2 | #2287 `Mg <- (Ba<=0, ID<=1, K<=0.4, Na<=0.4, Si<=0.1) [RHS<=0.2]` | #2235, #2288 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.1 | #2381 `Mg <- (Al<=0.1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.1]` | #2383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2511 `Al <- (Ba<=0, Ca<=0, Si<=0.4, Type<=1) [RHS<=1.2]` | #2410, #2461 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2429 `Al <- (Ba<=0, Ca<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2411, #2425, #2446, #2458, #2488, #2491, #2492, #2498, #2516 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2460 `Al <- (Ba<=0, Ca<=0, Na<=1.1, Si<=0.6, Type<=3) [RHS<=1.2]` | #2414, #2463 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2418 `Al <- (Ca<=0, Mg<=0.3, Si<=0.4) [RHS<=1.2]` | #2443 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2420 `Al <- (Ca<=1, ID<=12, K<=0.7, Na<=0.3) [RHS<=1.2]` | #2487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2477 `Al <- (ID<=9, Mg<=0.2, Na<=0.2) [RHS<=1.2]` | #2421 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2422 `Al <- (Ca<=3, ID<=4, Mg<=1, Na<=0.3) [RHS<=1.2]` | #2470, #2504 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1.2 | #2435 `Al <- (Ca<=3, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.2]` | #2424 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2530 `Al <- (Ca<=2, ID<=12, Na<=0.2) [RHS<=1.2]` | #2426, #2464, #2469, #2503, #2514 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #2515 `Al <- (Ba<=0, ID<=12, Na<=0.3, Si<=1.2) [RHS<=1.2]` | #2427, #2471, #2473 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2430 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Type<=1) [RHS<=1.2]` | #2462, #2490 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2439 `Al <- (Ca<=1, Mg<=0.3, Na<=0.3) [RHS<=1.2]` | #2431, #2440, #2441, #2444, #2445 | condizione ridondante × 5 |
| RHS=Al, soglia 1.2 | #2496 `Al <- (Ba<=0, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2433, #2493 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2434 `Al <- (Ca<=1, Mg<=0.4, Na<=0.3, Type<=2) [RHS<=1.2]` | #2436, #2457, #2459, #2489 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.2 | #2480 `Al <- (Ca<=3, Na<=0.1, Type<=0) [RHS<=1.2]` | #2437, #2468, #2533 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2447 `Al <- (Ca<=2, Mg<=0.5, Na<=0, Si<=0.2) [RHS<=1.2]` | #2531 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2451 `Al <- (Ca<=1, K<=0.3, Na<=0.4, Si<=0.1) [RHS<=1.2]` | #2524 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2505 `Al <- (K<=0.4, Na<=0.3, Si<=0) [RHS<=1.2]` | #2452 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2454 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3) [RHS<=1.2]` | #2517, #2519 | condizione ridondante × 2 |
| RHS=Al, soglia 1.2 | #2455 `Al <- (Ba<=0, Ca<=1, K<=0.4, Si<=0.1) [RHS<=1.2]` | #2518 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2466 `Al <- (Ca<=1, K<=0, Na<=0.3, Type<=2) [RHS<=1.2]` | #2527 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2472 `Al <- (Ba<=1, Ca<=3, ID<=7, Mg<=1.2, Na<=0.3) [RHS<=1.2]` | #2483 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2478 `Al <- (ID<=10, K<=1.2, Na<=0.1) [RHS<=1.2]` | #2529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2479 `Al <- (ID<=9, K<=1.2, Na<=0.2) [RHS<=1.2]` | #2502 | condizione ridondante × 1 |
| RHS=Al, soglia 1.2 | #2497 `Al <- (Ca<=1, ID<=12, Si<=0.6) [RHS<=1.2]` | #2507 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2499 `Al <- (Ba<=2, ID<=12, K<=1.2, Na<=0.3, Type<=0) [RHS<=1.2]` | #2509 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.2 | #2512 `Al <- (Ba<=0, Ca<=6, Si<=0.5, Type<=0) [RHS<=1.2]` | #2508, #2510 | sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2598 `Al <- (K<=0.4, Si<=0.6, Type<=0) [RHS<=1.1]` | #2534, #2648, #2682, #2695 | condizione ridondante × 4 |
| RHS=Al, soglia 1.1 | #2535 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.4, Type<=4) [RHS<=1.1]` | #2546 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2698 `Al <- (Ba<=0, Na<=1.1, Si<=0.5, Type<=0) [RHS<=1.1]` | #2536, #2582, #2621, #2647 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2594 `Al <- (Ca<=0, Mg<=1.2, Si<=0.4, Type<=1) [RHS<=1.1]` | #2537, #2547 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2538 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.6, Type<=3) [RHS<=1.1]` | #2544, #2684 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2540 `Al <- (Ba<=0, Ca<=1, K<=0.1, Si<=0.3, Type<=4) [RHS<=1.1]` | #2711 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2615 `Al <- (Ba<=0, Ca<=0, K<=0.4, Si<=0.3) [RHS<=1.1]` | #2541, #2545, #2551, #2622, #2701, #2713 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2583 `Al <- (Ca<=0, Mg<=1.2, Na<=0.3, Type<=1) [RHS<=1.1]` | #2542, #2549, #2587, #2620, #2675 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2617 `Al <- (Ca<=1, K<=0.2, Mg<=1.2, Na<=0.3, Type<=1) [RHS<=1.1]` | #2548, #2550, #2618 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2553 `Al <- (Ca<=0, Mg<=0.2, Si<=0.4) [RHS<=1.1]` | #2601 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2554 `Al <- (ID<=6, Si<=0.6) [RHS<=1.1]` | #2654, #2667 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2669 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=1) [RHS<=1.1]` | #2556, #2668, #2690 | sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2557 `Al <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.2) [RHS<=1.1]` | #2628, #2673, #2703, #2710 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2558 `Al <- (Ca<=3, ID<=2, Mg<=1, Na<=0.3) [RHS<=1.1]` | #2691 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2559 `Al <- (ID<=7, Mg<=1.2, Na<=1.1, Si<=0.6) [RHS<=1.1]` | #2599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2560 `Al <- (ID<=7, K<=0.7, Si<=0.3) [RHS<=1.1]` | #2725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2726 `Al <- (ID<=9, Na<=0.2, Si<=1.2) [RHS<=1.1]` | #2561, #2651 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2655 `Al <- (Ca<=1, ID<=11, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2562, #2607, #2653, #2657, #2670, #2671, #2719 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 1.1 | #2586 `Al <- (Ca<=1, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2563, #2591 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2694 `Al <- (Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1.1]` | #2564, #2574, #2590, #2627, #2663, #2666, #2696 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2708 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=1.2) [RHS<=1.1]` | #2565, #2616, #2630, #2645 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2723 `Al <- (Ca<=2, ID<=12, Na<=0.1) [RHS<=1.1]` | #2566, #2709 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2652 `Al <- (ID<=7, K<=0.5, Na<=0.3) [RHS<=1.1]` | #2567, #2683, #2728 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2722 `Al <- (Ca<=2, ID<=11, Na<=0.2) [RHS<=1.1]` | #2568, #2692, #2700 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2575 `Al <- (Ca<=0, Mg<=0.4, Na<=0.3) [RHS<=1.1]` | #2569, #2593, #2603 | condizione ridondante × 3 |
| RHS=Al, soglia 1.1 | #2602 `Al <- (Ca<=1, Mg<=1.2, Na<=0.3, Si<=0.8) [RHS<=1.1]` | #2570, #2571, #2635, #2677, #2678, #2679 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1.1 | #2738 `Al <- (Na<=0.6, Si<=0.5, Type<=0) [RHS<=1.1]` | #2572, #2665 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2737 `Al <- (Na<=0.1, Si<=1.1, Type<=0) [RHS<=1.1]` | #2573, #2626, #2634, #2659, #2661 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1.1 | #2577 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=1.2) [RHS<=1.1]` | #2681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2579 `Al <- (ID<=12, Na<=1.1, Si<=0.6, Type<=0) [RHS<=1.1]` | #2588 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2632 `Al <- (ID<=12, K<=0.5, Na<=0.3, Type<=0) [RHS<=1.1]` | #2580, #2699 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2584 `Al <- (Ca<=2, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #2625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2633 `Al <- (K<=0.2, Na<=0.3, Type<=0) [RHS<=1.1]` | #2585 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2604 `Al <- (Ca<=1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=1.1]` | #2605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2614 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0.1) [RHS<=1.1]` | #2606, #2712 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2608 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #2685 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2611 `Al <- (Ca<=1, K<=0, Na<=0.4, Si<=0.3) [RHS<=1.1]` | #2735 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2687 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.8) [RHS<=1.1]` | #2637, #2714 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2638 `Al <- (Ca<=1, K<=0.5, Mg<=0.7, Na<=0.2) [RHS<=1.1]` | #2639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2640 `Al <- (Ca<=1, K<=0, Na<=0.1, Type<=3) [RHS<=1.1]` | #2729 | condizione ridondante × 1 |
| RHS=Al, soglia 1.1 | #2658 `Al <- (Ca<=1, Na<=0, Type<=2) [RHS<=1.1]` | #2642, #2643 | condizione ridondante × 2 |
| RHS=Al, soglia 1.1 | #2650 `Al <- (ID<=10, K<=0.5, Na<=0.1) [RHS<=1.1]` | #2727 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2656 `Al <- (Ca<=1, ID<=12, K<=0.7, Si<=0.2) [RHS<=1.1]` | #2672 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2674 `Al <- (Ba<=0, Ca<=1, K<=0.5, Na<=0.1, Type<=2) [RHS<=1.1]` | #2676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2688 `Al <- (Ba<=1, Ca<=3, Na<=0, Si<=0.2) [RHS<=1.1]` | #2720 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1.1 | #2689 `Al <- (Ba<=0, ID<=8, K<=0.7, Si<=0.6) [RHS<=1.1]` | #2707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2739 `Al <- (Ba<=1, ID<=6, Mg<=1.2, Si<=0.3) [RHS<=1]` | #2985 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2740 `Al <- (Ba<=1, ID<=3, Mg<=1.2, Si<=0.4) [RHS<=1]` | #2759, #2984 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2741 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Si<=0.6) [RHS<=1]` | #2986 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3006 `Al <- (Ba<=1, ID<=12, Na<=0.2, Si<=0.9) [RHS<=1]` | #2743, #2753, #2802, #2868, #2927 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2744 `Al <- (ID<=12, K<=0.5, Mg<=1.2, Na<=0.3, Type<=0) [RHS<=1]` | #2859 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3005 `Al <- (Ba<=1, ID<=12, Na<=0.1, Si<=1) [RHS<=1]` | #2745, #2797, #2938 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2746 `Al <- (Mg<=1.2, Si<=0, Type<=0) [RHS<=1]` | #2923, #2989, #2993 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2914 `Al <- (ID<=12, K<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #2747, #2790, #2805, #2845, #2852, #2857, #2858, #2866, #2922, #2947, #2949 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2930 `Al <- (Ba<=0, Na<=0, Si<=0.2) [RHS<=1]` | #2750 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2752 `Al <- (Ba<=0, Ca<=1, Na<=0, Type<=2) [RHS<=1]` | #2803, #2810 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2754 `Al <- (ID<=12, Na<=1, Si<=0.2, Type<=0) [RHS<=1]` | #2800, #2856, #2899, #2921, #2946, #2951 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2825 `Al <- (ID<=4, Si<=0.2, Type<=1) [RHS<=1]` | #2755 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #3019 `Al <- (ID<=7, Na<=0.8, Si<=0.2) [RHS<=1]` | #2756, #2758, #2760, #2883, #2916 | condizione ridondante × 5 |
| RHS=Al, soglia 1 | #2889 `Al <- (ID<=8, K<=0.3, Si<=0.1) [RHS<=1]` | #2757, #2917, #2936, #2970, #3022 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 1 | #2762 `Al <- (Ca<=1, Mg<=0, Na<=0.2, Si<=0.8) [RHS<=1]` | #2779, #2784 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2906 `Al <- (Ca<=0, Mg<=1, Na<=0.2) [RHS<=1]` | #2764, #2787, #2904, #2909 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2982 `Al <- (Mg<=1.2, Na<=0.3, Si<=0) [RHS<=1]` | #2768 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2772 `Al <- (Ba<=1, ID<=2, Si<=0.4) [RHS<=1]` | #2811, #2821 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2774 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2804, #2973 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 1 | #2775 `Al <- (Ca<=1, K<=0.3, Mg<=0.7, Si<=0.1, Type<=3) [RHS<=1]` | #2815, #2816, #2873, #2990 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2777 `Al <- (Ba<=0, Ca<=1, Na<=0.1, Si<=0.5, Type<=2) [RHS<=1]` | #2877 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2782 `Al <- (K<=0.5, Na<=0, Type<=0) [RHS<=1]` | #2846, #2848, #2849, #2869, #2903, #2910, #2933, #2956 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2871 `Al <- (Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #2788, #2814, #2900 | condizione ridondante × 3 |
| RHS=Al, soglia 1 | #2823 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.6) [RHS<=1]` | #2791, #2792, #2915 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3000 `Al <- (Ba<=1, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #2793, #2831, #2840, #2959, #2963, #3009, #3010 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2861 `Al <- (Ba<=1, ID<=3, Si<=0.4, Type<=1) [RHS<=1]` | #2794, #2967, #3001 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2795 `Al <- (Ca<=1, ID<=8, Na<=0.7, Si<=0.4) [RHS<=1]` | #2844, #3002 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2796 `Al <- (Ca<=1, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2855, #2897, #2919, #2950 | condizione ridondante × 4 |
| RHS=Al, soglia 1 | #2798 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.6) [RHS<=1]` | #2806, #2854 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2801 `Al <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.9) [RHS<=1]` | #2836, #2867, #2882, #2997 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2807 `Al <- (ID<=12, K<=1.2, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #2851, #2865, #2948 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2808 `Al <- (ID<=12, K<=0.4, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3003 `Al <- (Ba<=0, ID<=8, Na<=0.8, Si<=0.3) [RHS<=1]` | #2822, #2972 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2824 `Al <- (K<=1.2, Na<=0, Si<=0.1) [RHS<=1]` | #2863, #2872, #2929, #2983, #2999 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2908 `Al <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=1]` | #2830, #2850, #2957, #2978, #2981, #2998, #3017 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2832 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=1]` | #2839 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2853 `Al <- (Ba<=1, ID<=7, Na<=1, Si<=0.3, Type<=1) [RHS<=1]` | #2833, #2893 | sbilanciata × 2 |
| RHS=Al, soglia 1 | #2964 `Al <- (ID<=7, K<=0.4, Na<=0.6, Si<=0.6) [RHS<=1]` | #2834, #2924 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2892 `Al <- (ID<=7, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=1]` | #2835, #2942, #2965 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 1 | #2837 `Al <- (Ca<=2, ID<=12, K<=0.7, Mg<=1.2, Na<=0.2) [RHS<=1]` | #2941 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2838 `Al <- (Ba<=1, ID<=3, Mg<=0.1, Na<=0.8, Si<=0.6) [RHS<=1]` | #2894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2870 `Al <- (Na<=0.1, Si<=1, Type<=0) [RHS<=1]` | #2905, #2932, #2934, #2954, #2992 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Al, soglia 1 | #3021 `Al <- (ID<=10, Na<=0.1, Si<=1) [RHS<=1]` | #2884, #2890 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2937 `Al <- (ID<=6, Mg<=1.2, Si<=0.2) [RHS<=1]` | #2885 | condizione ridondante × 1 |
| RHS=Al, soglia 1 | #2886 `Al <- (ID<=3, K<=0.3, Si<=0.6) [RHS<=1]` | #2913, #2960 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2920 `Al <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=1]` | #2895, #2896, #2898 | sbilanciata × 3 |
| RHS=Al, soglia 1 | #2901 `Al <- (Ba<=1, K<=0.4, Na<=0, Si<=1.2, Type<=3) [RHS<=1]` | #2902 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2925 `Al <- (Ba<=0, ID<=12, K<=0.4, Na<=0.3, Si<=1) [RHS<=1]` | #2939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #3011 `Al <- (Ba<=0, ID<=11, Na<=0.3, Si<=0.9) [RHS<=1]` | #2926, #2940 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2935 `Al <- (K<=1.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #2994 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2968 `Al <- (Ca<=2, ID<=6, Si<=0.3, Type<=1) [RHS<=1]` | #2952, #2958 | condizione ridondante × 2 |
| RHS=Al, soglia 1 | #2962 `Al <- (ID<=7, K<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #3007 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 1 | #2969 `Al <- (Ca<=6, ID<=12, Si<=0.1, Type<=0) [RHS<=1]` | #2971, #2987, #3026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 1 | #3023 `Al <- (Ca<=2, ID<=4, Na<=0.3) [RHS<=1]` | #3004 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3027 `Al <- (Ba<=1, ID<=2, Mg<=0.1, Si<=0.6) [RHS<=0.9]` | #3186, #3251, #3395 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3028 `Al <- (Ba<=1, ID<=3, Mg<=0.3, Si<=0.4) [RHS<=0.9]` | #3166, #3396 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3029 `Al <- (Ba<=1, ID<=6, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3379, #3403 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3032 `Al <- (ID<=9, K<=0.5, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=0.9]` | #3034 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3239 `Al <- (ID<=7, K<=0.4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3033 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3035 `Al <- (ID<=12, K<=0.5, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.9]` | #3113, #3204 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3038 `Al <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1) [RHS<=0.9]` | #3233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3039 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #3193, #3338, #3446 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3040 `Al <- (Ca<=2, ID<=4, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3200 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3346 `Al <- (ID<=10, Mg<=0.2, Na<=0) [RHS<=0.9]` | #3042, #3053, #3428, #3445 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3043 `Al <- (Mg<=0.6, Si<=0, Type<=0) [RHS<=0.9]` | #3119, #3209, #3297, #3406 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3044 `Al <- (Mg<=0.1, Si<=0.1, Type<=0) [RHS<=0.9]` | #3416 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3045 `Al <- (Ca<=2, ID<=10, K<=0.7, Mg<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3046, #3112, #3317 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3047 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.6, Type<=0) [RHS<=0.9]` | #3114, #3311 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3048 `Al <- (Ca<=2, ID<=10, Mg<=0.1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3060, #3115 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3049 `Al <- (Ba<=0, K<=0.2, Na<=0, Si<=0.5) [RHS<=0.9]` | #3075, #3086, #3109 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3050 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3) [RHS<=0.9]` | #3080, #3365 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3051 `Al <- (Ba<=1, K<=0.2, Na<=0, Si<=0.3) [RHS<=0.9]` | #3085, #3370 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3052 `Al <- (ID<=2, Na<=0.1) [RHS<=0.9]` | #3345 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3122 `Al <- (ID<=12, K<=0.3, Mg<=0.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #3058, #3304, #3312, #3314 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3198 `Al <- (Ba<=0, ID<=8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=0.9]` | #3059, #3274 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3175 `Al <- (ID<=7, K<=1.2, Mg<=0.3, Na<=0.7, Si<=0.4) [RHS<=0.9]` | #3061, #3196, #3197, #3270, #3315 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3316 `Al <- (Ca<=1, ID<=9, K<=0.4, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3062, #3372, #3374 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3250 `Al <- (ID<=2, K<=0.4, Si<=0.3) [RHS<=0.9]` | #3063, #3164 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3064 `Al <- (ID<=3, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=0.9]` | #3172, #3188, #3253 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3065 `Al <- (ID<=7, K<=0, Mg<=1.2, Si<=0.6) [RHS<=0.9]` | #3070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3066 `Al <- (ID<=7, K<=0.4, Mg<=0.3, Si<=0.3) [RHS<=0.9]` | #3121, #3171, #3272, #3278 | condizione ridondante × 4 |
| RHS=Al, soglia 0.9 | #3331 `Al <- (ID<=6, Mg<=0.3, Si<=0.2) [RHS<=0.9]` | #3068, #3236, #3238 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3249 `Al <- (ID<=8, K<=0, Si<=0.1) [RHS<=0.9]` | #3069 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3392 `Al <- (Mg<=0.1, Na<=0.3, Si<=0) [RHS<=0.9]` | #3071, #3132, #3376, #3402, #3405 | condizione ridondante × 5 |
| RHS=Al, soglia 0.9 | #3160 `Al <- (K<=0.2, Na<=0.3, Si<=0) [RHS<=0.9]` | #3083, #3341 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3430 `Al <- (ID<=1, Na<=1.2, Si<=0.6) [RHS<=0.9]` | #3087, #3145, #3246 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3089 `Al <- (Ba<=0, Ca<=1, K<=0.2, Si<=0) [RHS<=0.9]` | #3156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3090 `Al <- (Ba<=0, Ca<=1, K<=0, Si<=0.1) [RHS<=0.9]` | #3439 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3091 `Al <- (Ba<=1, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3139, #3319 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3092 `Al <- (Ba<=1, Mg<=0, Na<=0.7, Si<=0.4, Type<=0) [RHS<=0.9]` | #3382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3093 `Al <- (Ba<=0, Mg<=0, Na<=0.7, Si<=0.6, Type<=0) [RHS<=0.9]` | #3140, #3387 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3094 `Al <- (Ba<=1, Mg<=0, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.9]` | #3099, #3136, #3137, #3138, #3229, #3386 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Al, soglia 0.9 | #3096 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.9, Type<=0) [RHS<=0.9]` | #3134, #3324 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3097 `Al <- (Ba<=1, Mg<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.9]` | #3388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3105 `Al <- (Ba<=0, K<=0.4, Mg<=0.1, Na<=0, Si<=0.5) [RHS<=0.9]` | #3108, #3220, #3369 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3252 `Al <- (Ca<=1, ID<=12, Mg<=0, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3111, #3269, #3273 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3116 `Al <- (K<=0.4, Na<=0, Type<=0) [RHS<=0.9]` | #3125, #3207, #3216, #3279, #3283, #3286, #3320, #3350, #3351, #3411 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3120 `Al <- (ID<=12, K<=0, Mg<=0.1, Si<=0.6, Type<=0) [RHS<=0.9]` | #3299 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3159 `Al <- (Ba<=0, ID<=8, K<=0, Si<=0.3) [RHS<=0.9]` | #3123, #3124, #3305, #3378 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3126 `Al <- (Ba<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #3344, #3347, #3408 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.9 | #3423 `Al <- (ID<=4, Na<=0.2, Si<=1) [RHS<=0.9]` | #3129, #3225, #3230, #3442 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3130 `Al <- (Ca<=1, ID<=12, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3142, #3202, #3203 | condizione ridondante × 3 |
| RHS=Al, soglia 0.9 | #3131 `Al <- (Ca<=2, ID<=7, Na<=0.4, Si<=0.3) [RHS<=0.9]` | #3358, #3418 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3149 `Al <- (K<=0.4, Mg<=0, Si<=0.3, Type<=0) [RHS<=0.9]` | #3135 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3289 `Al <- (ID<=12, K<=0.3, Si<=0.3, Type<=0) [RHS<=0.9]` | #3141, #3144, #3212, #3214, #3292 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3293 `Al <- (ID<=12, K<=0.4, Si<=0.1, Type<=0) [RHS<=0.9]` | #3143, #3213 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3150 `Al <- (K<=0.7, Mg<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3415 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3157 `Al <- (Ca<=1, K<=0, Mg<=1.2, Si<=0.2) [RHS<=0.9]` | #3221, #3438 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3161 `Al <- (K<=0.2, Na<=0, Si<=0.1) [RHS<=0.9]` | #3342 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3247 `Al <- (ID<=7, K<=0.3, Si<=0.3) [RHS<=0.9]` | #3165, #3168, #3170, #3290, #3295, #3373 | condizione ridondante × 6 |
| RHS=Al, soglia 0.9 | #3174 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=0.9]` | #3195, #3268 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3245 `Al <- (ID<=7, K<=0.5, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3176, #3340 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3181 `Al <- (Ca<=1, ID<=12, K<=0.5, Mg<=0.1, Na<=0.3) [RHS<=0.9]` | #3178, #3371 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3179 `Al <- (Ca<=1, ID<=12, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3185, #3263, #3339 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3183 `Al <- (Ca<=2, ID<=11, K<=0.7, Mg<=0.1, Na<=0.2) [RHS<=0.9]` | #3265, #3448 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3190 `Al <- (Ba<=0, ID<=10, Mg<=0.1, Na<=0.3, Si<=0.9) [RHS<=0.9]` | #3336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3243 `Al <- (ID<=10, K<=1.2, Mg<=0.1, Na<=0.1) [RHS<=0.9]` | #3191, #3237, #3337 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Al, soglia 0.9 | #3194 `Al <- (Ba<=1, ID<=6, Mg<=0.1, Na<=0.7, Si<=0.6) [RHS<=0.9]` | #3267 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3215 `Al <- (Na<=1, Si<=0, Type<=0) [RHS<=0.9]` | #3280, #3309, #3352, #3412 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3381 `Al <- (Ca<=2, Mg<=0, Na<=0.6, Si<=0.6, Type<=0) [RHS<=0.9]` | #3219 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3327 `Al <- (ID<=7, Mg<=0.3, Si<=0.1) [RHS<=0.9]` | #3231, #3328, #3420 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3348 `Al <- (ID<=4, K<=1.2, Na<=0.1) [RHS<=0.9]` | #3232, #3422 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3427 `Al <- (ID<=9, Na<=0.2, Si<=0.9) [RHS<=0.9]` | #3240, #3356 | condizione ridondante × 2 |
| RHS=Al, soglia 0.9 | #3241 `Al <- (ID<=6, K<=0.5, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3332 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3260 `Al <- (Ca<=1, ID<=10, Mg<=0.3, Na<=1.1, Si<=0.2) [RHS<=0.9]` | #3447 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3307 `Al <- (Ca<=1, ID<=10, K<=0.7, Mg<=0.1, Si<=0.3) [RHS<=0.9]` | #3271, #3275 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3306 `Al <- (Ca<=1, ID<=8, K<=0.7, Mg<=0.2, Si<=0.3) [RHS<=0.9]` | #3276, #3302, #3380 | sbilanciata × 3 |
| RHS=Al, soglia 0.9 | #3310 `Al <- (K<=0, Si<=0.2, Type<=0) [RHS<=0.9]` | #3282 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3287 `Al <- (Ca<=2, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.9]` | #3321, #3409 | sbilanciata × 2 |
| RHS=Al, soglia 0.9 | #3323 `Al <- (K<=0.5, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.9]` | #3288 | condizione ridondante × 1 |
| RHS=Al, soglia 0.9 | #3325 `Al <- (Ba<=1, Ca<=3, ID<=2, Mg<=1.2, Na<=0.3) [RHS<=0.9]` | #3326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3343 `Al <- (ID<=1, Mg<=1, Na<=0.3) [RHS<=0.9]` | #3407, #3433 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.9 | #3357 `Al <- (ID<=8, K<=0.3, Na<=1.2, Si<=0.1) [RHS<=0.9]` | #3359 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.9 | #3404 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Si<=0.1) [RHS<=0.9]` | #3419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3549 `Al <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=0.8]` | #3449, #3750 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3572 `Al <- (Ba<=0, Mg<=0, Na<=0.5, Si<=0.6, Type<=0) [RHS<=0.8]` | #3451, #3453, #3558, #3588, #3589 | condizione ridondante × 5 |
| RHS=Al, soglia 0.8 | #3457 `Al <- (Ca<=1, ID<=9, K<=0.3, Na<=0.1) [RHS<=0.8]` | #3471, #3655 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3458 `Al <- (Ca<=1, ID<=9, K<=0, Na<=0.2) [RHS<=0.8]` | #3506, #3657, #3754 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3460 `Al <- (ID<=12, K<=0, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.8]` | #3463, #3712 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3461 `Al <- (ID<=12, K<=0.3, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=0.8]` | #3486, #3493, #3561, #3599, #3711, #3726 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3473 `Al <- (ID<=7, K<=0, Mg<=1.2, Na<=0.3) [RHS<=0.8]` | #3462 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3465 `Al <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3472, #3604 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3467 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3470, #3503, #3628, #3733 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Al, soglia 0.8 | #3468 `Al <- (ID<=10, K<=0.3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3492, #3663 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3616 `Al <- (ID<=7, K<=1.2, Na<=0) [RHS<=0.8]` | #3474, #3502, #3504, #3541, #3598, #3607, #3617, #3669, #3732, #3747 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3536 `Al <- (ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.8]` | #3476, #3478, #3563, #3618, #3659, #3684, #3701, #3720 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3479 `Al <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.8]` | #3512, #3528 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3508 `Al <- (K<=0.3, Na<=0.3, Si<=0, Type<=0) [RHS<=0.8]` | #3484, #3575, #3577, #3634, #3648, #3650, #3651, #3679, #3681, #3689 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3485 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.8]` | #3705, #3725 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3487 `Al <- (Ca<=1, ID<=10, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.8]` | #3488, #3509, #3510, #3525, #3526, #3591, #3592 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3497 `Al <- (Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.8]` | #3489, #3515, #3531, #3595, #3708 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3491 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3516, #3532, #3596 | condizione ridondante × 3 |
| RHS=Al, soglia 0.8 | #3496 `Al <- (Ca<=1, ID<=9, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3707 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3704 `Al <- (ID<=7, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.8]` | #3500, #3723, #3730 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3501 `Al <- (Ca<=2, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.8]` | #3731 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3513 `Al <- (Ca<=2, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.8]` | #3560, #3593 | sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3728 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=0.8]` | #3514, #3530, #3533, #3562, #3594, #3672, #3706, #3709 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Al, soglia 0.8 | #3517 `Al <- (Ba<=1, K<=0, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.8]` | #3746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3520 `Al <- (Ba<=1, K<=0, Na<=0.2, Si<=0.1) [RHS<=0.8]` | #3569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3521 `Al <- (Ca<=2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #3583 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3658 `Al <- (ID<=1, K<=0.4, Na<=0.7, Si<=0.6) [RHS<=0.8]` | #3524, #3627, #3664, #3700, #3710, #3722, #3734 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Al, soglia 0.8 | #3529 `Al <- (ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.8]` | #3559 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3537 `Al <- (ID<=1, K<=0, Si<=0.6, Type<=0) [RHS<=0.8]` | #3619, #3660 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3539 `Al <- (Ca<=2, Mg<=0.2, Si<=0, Type<=0) [RHS<=0.8]` | #3653, #3715 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3656 `Al <- (ID<=9, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.8]` | #3564 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3600 `Al <- (Ba<=1, ID<=12, K<=0, Mg<=0.1, Na<=0.2) [RHS<=0.8]` | #3714 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3601 `Al <- (Ba<=0, ID<=3, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #3606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3614 `Al <- (ID<=1, K<=1.2, Na<=0.3) [RHS<=0.8]` | #3608, #3621, #3748 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3693 `Al <- (K<=0.1, Na<=0.3, Si<=0) [RHS<=0.8]` | #3611 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3629 `Al <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.5) [RHS<=0.8]` | #3666, #3736 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.8 | #3630 `Al <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.3) [RHS<=0.8]` | #3637, #3737 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3636 `Al <- (ID<=12, K<=0, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.8]` | #3713 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.8 | #3687 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.8]` | #3699, #3721 | condizione ridondante × 2 |
| RHS=Al, soglia 0.8 | #3691 `Al <- (Ca<=2, ID<=2, Mg<=0.2, Si<=0.1) [RHS<=0.8]` | #3702 | condizione ridondante × 1 |
| RHS=Al, soglia 0.8 | #3735 `Al <- (Ba<=1, ID<=1, Na<=1.2, Si<=0.1) [RHS<=0.8]` | #3739 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3847 `Al <- (Ca<=2, ID<=1, Si<=0.1) [RHS<=0.7]` | #3757 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3758 `Al <- (Ba<=1, ID<=2, Mg<=0, Si<=0.1) [RHS<=0.7]` | #4074 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3761 `Al <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #3765, #3956 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3811 `Al <- (Ba<=0, Ca<=1, ID<=12, Na<=0) [RHS<=0.7]` | #3763, #3822, #3841, #3852, #3853, #3872, #3873, #3915, #3920, #3928, #3930, #3979, #4000, #4022, #4030, #4083, #4084 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.7 | #3832 `Al <- (Ca<=2, ID<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #3771, #3882, #3907, #4085 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3986 `Al <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.7]` | #3785, #3947, #3951 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #3791 `Al <- (Ba<=0, Ca<=1, ID<=10, K<=0.4, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3864 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3860 `Al <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #3792, #3865 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3809 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.7]` | #3793, #3821, #3857, #3866 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3794 `Al <- (Ba<=0, Ca<=1, ID<=12, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=0.7]` | #3867 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3808 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.5, Type<=0) [RHS<=0.7]` | #3795, #3820 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3801 `Al <- (Ba<=0, K<=0, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #4098 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3899 `Al <- (Ba<=1, ID<=3, Mg<=0, Na<=0.3, Si<=0.7) [RHS<=0.7]` | #3803 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4012 `Al <- (Ba<=0, ID<=12, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.7]` | #3805, #4058 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3859 `Al <- (Ba<=0, Ca<=1, ID<=10, Mg<=0.1, Na<=0.5, Si<=0.5) [RHS<=0.7]` | #3807, #3861 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3816 `Al <- (Ca<=2, ID<=1, K<=0.4, Si<=0.3) [RHS<=0.7]` | #3813, #3881, #3895, #3908, #3988, #4034, #4038, #4099 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #3824 `Al <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3814 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3818 `Al <- (Ca<=2, ID<=2, K<=0.3, Si<=0.1) [RHS<=0.7]` | #3893, #3989 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3819 `Al <- (Ba<=1, ID<=1, Na<=0.2) [RHS<=0.7]` | #3891, #4020, #4094 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3825 `Al <- (Ca<=2, ID<=10, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #4049, #4090 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3826 `Al <- (Ca<=2, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3911, #4047, #4086 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3827 `Al <- (Ca<=2, ID<=10, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #4041, #4048 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #3833 `Al <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3995, #4040, #4044, #4088 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4039 `Al <- (ID<=8, K<=0.3, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3842, #3883, #3938, #3952, #3994 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #4032 `Al <- (ID<=9, K<=0, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #3843, #3897, #3939, #3949, #3999 | condizione ridondante × 5 |
| RHS=Al, soglia 0.7 | #4042 `Al <- (ID<=8, K<=0.4, Na<=0.2, Si<=0.5) [RHS<=0.7]` | #3844, #3884, #3990, #4031 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Al, soglia 0.7 | #3904 `Al <- (Ba<=0, ID<=8, Mg<=0.2, Na<=0.8, Si<=0.1) [RHS<=0.7]` | #3856 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3916 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.1, Si<=0.5) [RHS<=0.7]` | #3862 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #3869 `Al <- (Fe<=0, ID<=1, K<=0.4, Na<=1.2, Si<=0.3) [RHS<=0.7]` | #3870, #3957, #4080 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.7 | #4029 `Al <- (ID<=3, K<=0.3, Na<=0.2, Si<=0.7) [RHS<=0.7]` | #3875, #3889 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3885 `Al <- (ID<=7, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3905, #3975 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #4051 `Al <- (ID<=4, K<=0.3, Na<=0.3, Si<=0.3) [RHS<=0.7]` | #3886, #3890, #3970, #4053 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3892 `Al <- (ID<=10, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3918 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3894 `Al <- (ID<=8, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #3903, #3974 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.7 | #3910 `Al <- (Ba<=1, ID<=1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=0.7]` | #4076 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3912 `Al <- (Ba<=0, ID<=11, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.7]` | #3922, #3971 | sbilanciata × 2 |
| RHS=Al, soglia 0.7 | #3913 `Al <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #3991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #3914 `Al <- (Ba<=0, ID<=2, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #4077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4091 `Al <- (Ba<=0, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.7]` | #3921 | condizione ridondante × 1 |
| RHS=Al, soglia 0.7 | #4050 `Al <- (ID<=2, K<=0.3, Na<=1.2, Si<=0.1) [RHS<=0.7]` | #3923, #4078 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #4071 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Si<=0.3) [RHS<=0.7]` | #3941, #4075 | condizione ridondante × 2 |
| RHS=Al, soglia 0.7 | #3953 `Al <- (Ca<=3, ID<=3, K<=0, Na<=0.2) [RHS<=0.7]` | #3955 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4037 `Al <- (ID<=1, K<=0.3, Na<=0.5, Si<=0.6) [RHS<=0.7]` | #3964, #3992, #4060 | condizione ridondante × 3 |
| RHS=Al, soglia 0.7 | #4043 `Al <- (ID<=2, K<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.7]` | #3980, #4087 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.7 | #4046 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.7]` | #3997 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4103 `Al <- (Ba<=0, K<=0, Mg<=0.2, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4292 `Al <- (ID<=10, K<=0.3, Na<=0.3, Si<=0) [RHS<=0.6]` | #4105, #4162, #4191, #4218, #4226, #4273, #4274, #4397, #4438, #4471 | condizione ridondante × 10 |
| RHS=Al, soglia 0.6 | #4161 `Al <- (Ba<=0, K<=0, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #4109 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4163 `Al <- (Ba<=0, K<=0, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4110, #4116, #4117, #4188, #4193, #4214, #4345, #4402 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4125 `Al <- (Ca<=2, ID<=2, Mg<=0.1, Na<=0.1) [RHS<=0.6]` | #4130, #4157, #4277 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.6 | #4261 `Al <- (ID<=1, K<=0.4, Na<=0.2) [RHS<=0.6]` | #4127, #4129, #4139, #4158, #4159, #4439 | condizione ridondante × 6 |
| RHS=Al, soglia 0.6 | #4257 `Al <- (ID<=2, K<=0, Na<=0.2) [RHS<=0.6]` | #4128 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4133 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0.4, Si<=0.4) [RHS<=0.6]` | #4190, #4317, #4322, #4427, #4473 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4172 `Al <- (ID<=1, K<=0, Si<=0.3, Type<=0) [RHS<=0.6]` | #4134, #4195, #4264, #4295, #4323, #4390 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.6 | #4289 `Al <- (ID<=4, K<=0.4, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #4138, #4198, #4199, #4202, #4213, #4381, #4405, #4429 | condizione ridondante × 8 |
| RHS=Al, soglia 0.6 | #4142 `Al <- (Ca<=2, ID<=3, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #4315, #4383, #4413, #4418 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4258 `Al <- (ID<=1, K<=0.3, Na<=0.3) [RHS<=0.6]` | #4151, #4391, #4436 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4154 `Al <- (Ba<=0, ID<=5, K<=0.4, Na<=0) [RHS<=0.6]` | #4248, #4252, #4254, #4275, #4293, #4325, #4374, #4388, #4434, #4444, #4445, #4456 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Al, soglia 0.6 | #4155 `Al <- (Ba<=0, ID<=4, K<=0.3, Na<=0.1) [RHS<=0.6]` | #4244 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4169 `Al <- (Ba<=0, Ca<=2, ID<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #4197, #4399, #4469 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4308 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=0.1, Na<=0.5, Si<=0.6) [RHS<=0.6]` | #4179, #4334, #4346 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4309 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #4180, #4342 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4310 `Al <- (Ba<=0, ID<=10, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #4181, #4339 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4337 `Al <- (Ba<=0, ID<=12, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3, Type<=0) [RHS<=0.6]` | #4183, #4184, #4187, #4335, #4338, #4343 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4237 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4186, #4266, #4344, #4366, #4367 | condizione ridondante × 3; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4446 `Al <- (Ba<=1, ID<=1, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #4194 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4200 `Al <- (Ba<=0, ID<=4, K<=0, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #4382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4216 `Al <- (Ba<=0, Mg<=0, Na<=0.8, Si<=0.1, Type<=0) [RHS<=0.6]` | #4225 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4232 `Al <- (Ba<=0, ID<=12, Mg<=0.1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.6]` | #4238, #4362, #4370 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4233 `Al <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=0.6]` | #4268 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4291 `Al <- (ID<=5, K<=0.4, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4234, #4306 | condizione ridondante × 2 |
| RHS=Al, soglia 0.6 | #4247 `Al <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #4239, #4267, #4363 | condizione ridondante × 3 |
| RHS=Al, soglia 0.6 | #4243 `Al <- (Ba<=0, ID<=9, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.6]` | #4458 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4246 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #4457 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4278 `Al <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4297, #4406 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4294 `Al <- (ID<=5, K<=1.2, Na<=0.1, Si<=0.2) [RHS<=0.6]` | #4448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4296 `Al <- (ID<=1, K<=0.4, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #4408 | condizione ridondante × 1 |
| RHS=Al, soglia 0.6 | #4460 `Al <- (Ba<=0, ID<=12, K<=0.1, Mg<=0.1, Na<=0.3, Type<=0) [RHS<=0.6]` | #4303, #4352 | sbilanciata × 2 |
| RHS=Al, soglia 0.6 | #4305 `Al <- (Ba<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #4316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4355 `Al <- (Ba<=0, Fe<=0, ID<=1, K<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #4452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4415 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #4420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.6 | #4425 `Al <- (Ba<=0, ID<=8, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=0.6]` | #4440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4651 `Al <- (ID<=10, K<=0.2, Na<=0.3, Si<=0) [RHS<=0.5]` | #4483, #4538, #4546, #4574, #4609, #4691, #4713, #4734, #4759 | condizione ridondante × 9 |
| RHS=Al, soglia 0.5 | #4658 `Al <- (ID<=8, K<=0, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #4493, #4494, #4561, #4562, #4577, #4588, #4644, #4645, #4716, #4777 | condizione ridondante × 10 |
| RHS=Al, soglia 0.5 | #4506 `Al <- (Ca<=2, ID<=1, Mg<=0.2, Na<=0.2) [RHS<=0.5]` | #4511, #4531, #4553, #4613, #4708, #4731 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.5 | #4507 `Al <- (Ca<=2, ID<=2, Mg<=0, Na<=0.1) [RHS<=0.5]` | #4514 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4509 `Al <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4510 `Al <- (ID<=2, K<=0.1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #4527, #4702, #4729 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4512 `Al <- (ID<=1, K<=0.3, Mg<=0.1, Na<=0.3) [RHS<=0.5]` | #4528, #4719, #4736 | condizione ridondante × 3 |
| RHS=Al, soglia 0.5 | #4516 `Al <- (Ba<=0, ID<=10, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.5]` | #4529, #4558, #4614, #4618, #4674, #4679, #4687, #4706, #4737, #4746, #4766, #4770 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 6 |
| RHS=Al, soglia 0.5 | #4623 `Al <- (Ca<=2, ID<=2, K<=0, Si<=0.1) [RHS<=0.5]` | #4570, #4647, #4652 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4646 `Al <- (ID<=1, K<=0, Na<=0.9, Si<=0.3) [RHS<=0.5]` | #4572, #4573, #4619, #4661, #4666, #4685, #4701, #4718, #4787 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4616 `Al <- (Ba<=0, ID<=8, K<=0, Mg<=1.2, Na<=0.1) [RHS<=0.5]` | #4769 | condizione ridondante × 1 |
| RHS=Al, soglia 0.5 | #4650 `Al <- (ID<=2, K<=1.2, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #4762 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.5 | #4653 `Al <- (ID<=4, K<=0, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #4667, #4690 | condizione ridondante × 2 |
| RHS=Al, soglia 0.5 | #4728 `Al <- (Ba<=0, ID<=1, Mg<=0.1, Na<=1, Si<=0.4) [RHS<=0.5]` | #4665, #4680, #4684, #4786 | condizione ridondante × 4 |
| RHS=Al, soglia 0.5 | #4741 `Al <- (Ba<=0, ID<=4, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.5]` | #4668, #4670 | condizione ridondante × 2 |
| RHS=Al, soglia 0.4 | #4814 `Al <- (Ba<=0, ID<=5, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.4]` | #4848, #4853, #4890, #4936 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Al, soglia 0.4 | #4881 `Al <- (Ba<=0, Ca<=2, ID<=1, K<=0, Mg<=0.1, Si<=0.6) [RHS<=0.4]` | #4888, #4892, #4959 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Al, soglia 0.4 | #4920 `Al <- (ID<=2, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Al, soglia 0.3 | #4972 `Al <- (Ca<=2, ID<=1, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #5002, #5010 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Al, soglia 0.3 | #4981 `Al <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0, Type<=0) [RHS<=0.3]` | #5014, #5035, #5038 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.2 | #5122 `Si <- (Al<=1.2, ID<=1, Na<=0.2) [RHS<=1.2]` | #5232, #5423, #5501, #5539 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 1.2 | #5124 `Si <- (Al<=0, ID<=12, Na<=0.2) [RHS<=1.2]` | #5329 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5496 `Si <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5125, #5258 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5472 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5126, #5227, #5407, #5477 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5311 `Si <- (Al<=0.2, Ca<=0, Na<=0.3, Type<=3) [RHS<=1.2]` | #5127, #5139, #5161, #5178, #5182, #5183, #5184, #5185, #5186, #5187, #5215, #5428, #5433 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5540 `Si <- (Ca<=0, ID<=4, Na<=0.4) [RHS<=1.2]` | #5128, #5193, #5230, #5231, #5243, #5250, #5276, #5299, #5328, #5347, #5351, #5352, #5353, #5389, #5451, #5465, #5493, #5527, #5535 | condizione ridondante × 19 |
| RHS=Si, soglia 1.2 | #5333 `Si <- (Ca<=1, Mg<=0.4, Na<=0.1) [RHS<=1.2]` | #5129, #5259, #5335, #5381 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5289 `Si <- (Al<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1.2]` | #5130, #5473 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5131 `Si <- (ID<=12, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1.2]` | #5324, #5359, #5363, #5364, #5366, #5367, #5402, #5479 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5304 `Si <- (ID<=12, K<=1.2, Mg<=0.4, Na<=0.2) [RHS<=1.2]` | #5132, #5134, #5201 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5420 `Si <- (ID<=12, Mg<=0.2, Na<=0) [RHS<=1.2]` | #5133, #5196, #5229, #5255, #5256, #5300, #5325, #5330, #5350, #5388, #5442, #5443, #5444, #5450, #5509, #5541, #5542, #5543 | condizione ridondante × 18 |
| RHS=Si, soglia 1.2 | #5283 `Si <- (Al<=0.2, Ca<=1, ID<=4, Na<=0.2) [RHS<=1.2]` | #5135, #5297, #5305, #5348, #5419 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5136 `Si <- (Ca<=1, ID<=9, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5247, #5337 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5138 `Si <- (Al<=0.4, Ca<=0, K<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5142, #5156, #5169, #5181, #5374, #5378, #5383, #5456 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5162 `Si <- (Ba<=0, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5146, #5179, #5334, #5375, #5379, #5429, #5458 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5200 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1.2]` | #5155, #5531 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5260 `Si <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5157, #5189 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5158 `Si <- (ID<=1, Na<=0.1) [RHS<=1.2]` | #5164, #5206, #5315, #5422 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5499 `Si <- (Al<=0.6, Ca<=1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5163, #5267, #5336 | sbilanciata × 3 |
| RHS=Si, soglia 1.2 | #5165 `Si <- (Al<=0, Na<=0.2, Type<=0) [RHS<=1.2]` | #5166 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5261 `Si <- (Al<=0.2, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5170, #5171, #5320, #5476 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5174 `Si <- (Al<=1.2, Ca<=1, K<=0.1, Mg<=0, Na<=0.4) [RHS<=1.2]` | #5371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5274 `Si <- (Al<=0.3, K<=0.3, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5180, #5228 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5441 `Si <- (Ca<=1, ID<=2, K<=0) [RHS<=1.2]` | #5190, #5308 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5191 `Si <- (Ca<=3, ID<=5, K<=0, Mg<=0) [RHS<=1.2]` | #5306 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5197 `Si <- (Al<=1.1, ID<=4, Mg<=0.1, Na<=0.5) [RHS<=1.2]` | #5301, #5360, #5391, #5397, #5526 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5198 `Si <- (Al<=0.2, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5317 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5199 `Si <- (Al<=0.2, ID<=12, Mg<=0.1, Na<=0.4) [RHS<=1.2]` | #5524 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5202 `Si <- (Al<=0.1, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1.2]` | #5280, #5508, #5510, #5511, #5516 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5203 `Si <- (Al<=0, ID<=4, Mg<=0.5, Na<=1.2) [RHS<=1.2]` | #5205, #5278, #5512, #5513, #5515 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 1.2 | #5204 `Si <- (Al<=0, ID<=11, Mg<=0.3, Na<=1.1) [RHS<=1.2]` | #5466 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5207 `Si <- (Ba<=0, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5238, #5370, #5399, #5417 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5208 `Si <- (Ba<=0, Ca<=1, ID<=3, Na<=0.4) [RHS<=1.2]` | #5369, #5393, #5400 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5211 `Si <- (Ca<=3, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5270, #5386 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5212 `Si <- (Ca<=1, K<=0.1, Mg<=0, Na<=0.3) [RHS<=1.2]` | #5273, #5436 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5213 `Si <- (Ca<=1, K<=0, Mg<=1.2, Na<=0.2) [RHS<=1.2]` | #5214, #5387 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5262 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.5) [RHS<=1.2]` | #5217 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5408 `Si <- (Al<=0.7, K<=0.3, Mg<=0.3, Na<=0.1, Type<=0) [RHS<=1.2]` | #5219 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5401 `Si <- (Al<=0.2, K<=0, Mg<=0.4, Na<=0.4, Type<=1) [RHS<=1.2]` | #5220 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5291 `Si <- (Al<=0, Mg<=0.4, Na<=0.3) [RHS<=1.2]` | #5221, #5269 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5268 `Si <- (Al<=0, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5222, #5223, #5224, #5413 | condizione ridondante × 4 |
| RHS=Si, soglia 1.2 | #5440 `Si <- (Ba<=0, Ca<=1, ID<=12, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #5239, #5438 | sbilanciata × 2 |
| RHS=Si, soglia 1.2 | #5434 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.8, Na<=0.3, Type<=0) [RHS<=1.2]` | #5241, #5478 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5244 `Si <- (Ba<=0, K<=0.1, Mg<=0.1, Na<=0.2) [RHS<=1.2]` | #5385, #5411, #5520 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5245 `Si <- (Ca<=1, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5468, #5469 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5302 `Si <- (ID<=9, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #5248, #5470 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5249 `Si <- (Ca<=1, ID<=5, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5395 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5331 `Si <- (Ca<=1, Mg<=0, Na<=0.2) [RHS<=1.2]` | #5266 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5275 `Si <- (Al<=0.1, Ca<=1, ID<=4, Na<=0.3) [RHS<=1.2]` | #5339, #5416 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5287 `Si <- (Al<=0.3, Ba<=2, Ca<=3, ID<=2, K<=0.2, Mg<=0.1) [RHS<=1.2]` | #5448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5288 `Si <- (Al<=0.6, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5474 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5292 `Si <- (Al<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1.2]` | #5495 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5356 `Si <- (K<=0.1, Mg<=0.4, Na<=0) [RHS<=1.2]` | #5294, #5384, #5471 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 1.2 | #5295 `Si <- (Ca<=1, ID<=10, K<=0, Na<=0.4) [RHS<=1.2]` | #5296, #5303, #5518 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5298 `Si <- (Ca<=1, ID<=4, K<=0.4, Na<=0.4) [RHS<=1.2]` | #5307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5338 `Si <- (Ca<=0, ID<=12, Mg<=0.8, Na<=0.4, Type<=0) [RHS<=1.2]` | #5309, #5452, #5486, #5505 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5310 `Si <- (Al<=0.1, Ca<=0, Na<=0.4, Type<=0) [RHS<=1.2]` | #5314, #5432, #5494 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5312 `Si <- (Al<=0.1, Ca<=0, Na<=0.3, Type<=4) [RHS<=1.2]` | #5430, #5431, #5455 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5316 `Si <- (Al<=0.3, Ba<=2, ID<=1, Mg<=0.1, Na<=1.2) [RHS<=1.2]` | #5487 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5318 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.1, Na<=0.7) [RHS<=1.2]` | #5437 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5361 `Si <- (Al<=0.2, ID<=12, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.2]` | #5319, #5462 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5321 `Si <- (Al<=0.2, Ca<=0, Na<=0.1) [RHS<=1.2]` | #5502 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5344 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5345 `Si <- (Al<=0.1, Ca<=1, ID<=5, K<=0.4, Na<=0.7) [RHS<=1.2]` | #5532 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5357 `Si <- (Al<=0.3, ID<=4, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5445, #5446, #5463 | condizione ridondante × 3 |
| RHS=Si, soglia 1.2 | #5376 `Si <- (Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6, Type<=1) [RHS<=1.2]` | #5454 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5377 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.5, Type<=0) [RHS<=1.2]` | #5404, #5519 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.2 | #5392 `Si <- (Ba<=0, ID<=12, K<=0, Mg<=0.4, Na<=0.6) [RHS<=1.2]` | #5449 | condizione ridondante × 1 |
| RHS=Si, soglia 1.2 | #5403 `Si <- (Al<=0.2, K<=0.1, Mg<=0.4, Na<=0.4, Type<=0) [RHS<=1.2]` | #5410 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5412 `Si <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.2, Type<=1) [RHS<=1.2]` | #5521 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5435 `Si <- (Al<=0.2, Ba<=0, Ca<=1, Mg<=0.1, Na<=0.4, Type<=0) [RHS<=1.2]` | #5480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.2 | #5491 `Si <- (Al<=0.6, Ca<=0, Mg<=0.9, Na<=0.3) [RHS<=1.2]` | #5453, #5506 | condizione ridondante × 2 |
| RHS=Si, soglia 1.2 | #5523 `Si <- (Al<=0.3, Ca<=1, ID<=9, Mg<=0.1, Na<=0.6) [RHS<=1.2]` | #5461 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5544 `Si <- (Al<=0, ID<=3, Na<=1.2) [RHS<=1.1]` | #5628, #5689, #5738, #5765 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5804 `Si <- (Al<=0.1, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5545, #5754 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5806 `Si <- (Al<=0, Mg<=0.6, Na<=0.5, Type<=0) [RHS<=1.1]` | #5546, #5608, #5763 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5771 `Si <- (Al<=0, Ca<=0, K<=0.1, Na<=0.5) [RHS<=1.1]` | #5547, #5548, #5549, #5550, #5551, #5556, #5557, #5606, #5660, #5663, #5664, #5669, #5674, #5679, #5680, #5785 | condizione ridondante × 16 |
| RHS=Si, soglia 1.1 | #5637 `Si <- (Ca<=1, Mg<=0.8, Na<=0.1, Type<=0) [RHS<=1.1]` | #5552, #5554 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5561 `Si <- (Al<=0.2, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5553, #5634, #5638, #5639, #5696, #5807 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5856 `Si <- (Ca<=0, ID<=3, Na<=0.4) [RHS<=1.1]` | #5555, #5571, #5573, #5576, #5583, #5585, #5586, #5631, #5647, #5756, #5780, #5822, #5834 | condizione ridondante × 13 |
| RHS=Si, soglia 1.1 | #5558 `Si <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0.2, Type<=0) [RHS<=1.1]` | #5761, #5762 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5559 `Si <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5760 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5635 `Si <- (Ca<=1, Mg<=0.1, Na<=0.2, Type<=0) [RHS<=1.1]` | #5560, #5727 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5562 `Si <- (Al<=0.7, Mg<=0, Na<=0.1) [RHS<=1.1]` | #5640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5563 `Si <- (Al<=0, Mg<=0.3, Na<=0.3) [RHS<=1.1]` | #5645, #5728 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5564 `Si <- (Ca<=1, ID<=4, K<=0, Na<=0.5) [RHS<=1.1]` | #5584, #5589, #5592, #5748, #5828 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5711 `Si <- (K<=0, Mg<=0, Na<=0.3, Type<=4) [RHS<=1.1]` | #5565, #5750 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5567 `Si <- (Ca<=1, ID<=4, K<=0.2, Na<=0.4) [RHS<=1.1]` | #5599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5621 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0, Na<=0.7) [RHS<=1.1]` | #5569, #5588, #5745, #5826 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5710 `Si <- (K<=0, Mg<=0, Na<=0.6, Type<=0) [RHS<=1.1]` | #5570, #5596 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5572 `Si <- (Ca<=1, ID<=4, Mg<=0.1, Na<=0.4) [RHS<=1.1]` | #5657, #5855 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5590 `Si <- (ID<=3, K<=1.2, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5574, #5582, #5732, #5736 | sbilanciata × 4 |
| RHS=Si, soglia 1.1 | #5575 `Si <- (Ca<=2, ID<=7, Mg<=0, Na<=0.2) [RHS<=1.1]` | #5591 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5579 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5580, #5600, #5737, #5854 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5581 `Si <- (Ca<=2, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1.1]` | #5597, #5658, #5764 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5593 `Si <- (ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=1.1]` | #5595, #5743 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5594 `Si <- (ID<=4, K<=0.5, Mg<=0, Na<=0.6) [RHS<=1.1]` | #5598, #5688, #5733, #5741 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5601 `Si <- (ID<=3, K<=0.4, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5742 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5825 `Si <- (Ca<=0, ID<=9, K<=0.2, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5613, #5792, #5827, #5835 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5729 `Si <- (Al<=0.1, ID<=4, Mg<=0.4, Na<=0.7) [RHS<=1.1]` | #5615, #5650, #5830, #5853 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1.1 | #5730 `Si <- (Al<=0, ID<=12, Mg<=0.4, Na<=0.8) [RHS<=1.1]` | #5622, #5623, #5684, #5685 | condizione ridondante × 4 |
| RHS=Si, soglia 1.1 | #5734 `Si <- (Al<=0.2, ID<=4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5624, #5627 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5625 `Si <- (Al<=0.2, Ba<=2, ID<=9, Mg<=0, Na<=0.7) [RHS<=1.1]` | #5690, #5777, #5796, #5797, #5836 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1.1 | #5629 `Si <- (Ba<=0, Ca<=1, Mg<=0.2, Na<=0.1, Type<=1) [RHS<=1.1]` | #5801, #5802, #5803 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5632 `Si <- (Ca<=0, Mg<=0.3, Na<=0.4, Type<=0) [RHS<=1.1]` | #5633, #5662, #5675, #5694, #5697, #5700, #5702, #5751, #5766, #5781, #5784, #5809 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1.1 | #5682 `Si <- (K<=0.1, Mg<=0.3, Na<=0) [RHS<=1.1]` | #5643, #5644, #5703, #5749, #5818 | condizione ridondante × 5 |
| RHS=Si, soglia 1.1 | #5659 `Si <- (Ba<=0, Ca<=1, K<=0.4, Mg<=0.8, Na<=0.1, Type<=1) [RHS<=1.1]` | #5772 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5666 `Si <- (Al<=0.6, Ca<=0, K<=0.1, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5701, #5752, #5783 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5677 `Si <- (Al<=0.2, Ca<=0, K<=0.4, Mg<=0.1, Na<=0.6) [RHS<=1.1]` | #5773 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5707 `Si <- (K<=0.1, Mg<=0.3, Na<=0.1, Type<=1) [RHS<=1.1]` | #5692, #5717, #5758 | condizione ridondante × 3 |
| RHS=Si, soglia 1.1 | #5712 `Si <- (Al<=0.2, K<=0.2, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5753 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5714 `Si <- (Al<=0.1, K<=0, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1.1]` | #5759 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5847 `Si <- (Al<=0.6, K<=0.3, Mg<=0.4, Na<=0) [RHS<=1.1]` | #5715, #5716 | condizione ridondante × 2 |
| RHS=Si, soglia 1.1 | #5718 `Si <- (Al<=0.7, K<=0.2, Mg<=0.2, Na<=0.2, Type<=0) [RHS<=1.1]` | #5719 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5722 `Si <- (Al<=0.3, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1.1]` | #5725 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1.1 | #5724 `Si <- (Al<=0.5, K<=0.3, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1.1]` | #5723, #5757 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5843 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=1.1]` | #5755 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5767 `Si <- (Al<=0.1, Ca<=0, K<=0.1, Na<=0.4) [RHS<=1.1]` | #5774 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5805 `Si <- (Al<=0.1, Mg<=0, Na<=0.4, Type<=0) [RHS<=1.1]` | #5775 | condizione ridondante × 1 |
| RHS=Si, soglia 1.1 | #5799 `Si <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.4, Na<=0.3, Type<=0) [RHS<=1.1]` | #5815 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5857 `Si <- (Al<=0, ID<=3, Na<=1.1) [RHS<=1]` | #6121, #6268 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5858 `Si <- (Al<=0.6, ID<=1, Na<=0.2) [RHS<=1]` | #5881, #5899, #5923, #5987, #6119, #6168, #6169 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5941 `Si <- (Al<=0.2, Ca<=2, Na<=0, Type<=0) [RHS<=1]` | #5859, #5866, #5937, #5995, #6013, #6153, #6223 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #6221 `Si <- (Al<=0.2, Mg<=0.4, Na<=0.1, Type<=0) [RHS<=1]` | #5860, #6130, #6135 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5996 `Si <- (Ca<=0, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #5861, #5930, #5938, #5982, #5993, #5998, #6032, #6033, #6049, #6069, #6070, #6072, #6073, #6074, #6147, #6149, #6175, #6177, #6197, #6228, #6232 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #6171 `Si <- (Al<=0, Ca<=0, K<=0.1, Na<=0.3) [RHS<=1]` | #5863, #5865, #5936, #6042, #6048, #6050, #6150, #6151, #6154, #6155, #6158, #6162, #6178, #6179, #6180, #6227 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6220 `Si <- (Al<=0.1, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #5870, #5983, #6141 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #6282 `Si <- (Ca<=0, ID<=3, Na<=0.3) [RHS<=1]` | #5871, #5875, #5877, #5890, #5892, #5896, #6003, #6024, #6025, #6028, #6034, #6035, #6036, #6037, #6087, #6089, #6093, #6170, #6186, #6206, #6207, #6210, #6229, #6233, #6239, #6242, #6243, #6244, #6245, #6247, #6248, #6249, #6250, #6251, #6259, #6264, #6265 | condizione ridondante × 37 |
| RHS=Si, soglia 1 | #5872 `Si <- (Ca<=1, ID<=11, K<=0, Na<=0.3) [RHS<=1]` | #5917, #6253 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5874 `Si <- (Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=1]` | #5909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5876 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.6) [RHS<=1]` | #5878, #5885, #5886, #5888, #5910, #5920, #6008 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5879 `Si <- (Al<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #5934, #6009, #6011, #6012, #6218, #6222 | condizione ridondante × 6 |
| RHS=Si, soglia 1 | #5882 `Si <- (ID<=7, K<=1.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6006 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6109 `Si <- (Al<=0.6, ID<=3, Mg<=0.1, Na<=0.3) [RHS<=1]` | #5883 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5884 `Si <- (ID<=4, K<=1.2, Mg<=0, Na<=0.4, Type<=0) [RHS<=1]` | #6005 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6164 `Si <- (ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5887, #6279 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5889 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.4) [RHS<=1]` | #6007, #6241 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5891 `Si <- (Ca<=1, ID<=12, Mg<=1.2, Na<=0) [RHS<=1]` | #5988, #5989, #5990, #6038, #6079, #6187, #6188, #6194, #6195, #6196, #6270, #6283 | condizione ridondante × 12 |
| RHS=Si, soglia 1 | #5893 `Si <- (Ca<=2, ID<=12, Mg<=0, Na<=0.1) [RHS<=1]` | #5911 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5895 `Si <- (Ca<=4, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5913, #6112 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6165 `Si <- (ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #5897, #5922, #6118 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #5900 `Si <- (Ca<=3, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #5901, #5914, #6122 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 1 | #5902 `Si <- (Ca<=1, ID<=12, Mg<=0.2, Na<=0.2) [RHS<=1]` | #5916, #6255 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6281 `Si <- (Ca<=1, ID<=1, Na<=0.4) [RHS<=1]` | #5906, #6120 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5908 `Si <- (ID<=4, K<=0.3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6238, #6246 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5912 `Si <- (ID<=12, K<=0.4, Mg<=0, Na<=0.2) [RHS<=1]` | #6102, #6115 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #5915 `Si <- (ID<=3, K<=0.4, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5921, #5947, #5950, #6092 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5918 `Si <- (ID<=2, K<=0, Mg<=0.4, Na<=0.7) [RHS<=1]` | #5919, #5924, #6054, #6059, #6061, #6066 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6010 `Si <- (Al<=0, K<=0.2, Na<=0.3, Type<=0) [RHS<=1]` | #5928, #6128, #6138, #6219 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6274 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.2) [RHS<=1]` | #5939 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5945 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6052, #6091 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 1 | #5946 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.7) [RHS<=1]` | #5954, #6053 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #5948 `Si <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=1]` | #5953, #6080, #6090 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 1 | #6099 `Si <- (Al<=0, ID<=12, Mg<=0.4, Na<=0.7) [RHS<=1]` | #5949, #6015, #6062, #6100, #6116, #6263, #6269 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6105 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.7) [RHS<=1]` | #5951, #6185, #6261 | condizione ridondante × 3 |
| RHS=Si, soglia 1 | #6113 `Si <- (Al<=0.3, ID<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #5952 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5955 `Si <- (Al<=0.2, Ba<=0, ID<=4, Mg<=0.2, Na<=0.4) [RHS<=1]` | #6086, #6254 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6084 `Si <- (Ba<=0, Ca<=0, ID<=3, Na<=0.4) [RHS<=1]` | #5972, #5973 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #5992 `Si <- (Al<=0, ID<=12, K<=0.3, Na<=0.3) [RHS<=1]` | #6067, #6107, #6117 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5997 `Si <- (Ca<=1, Mg<=0.1, Na<=0.1, Type<=0) [RHS<=1]` | #6081, #6129 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #5999 `Si <- (Ca<=1, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #6082, #6137 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6064 `Si <- (Al<=0.3, ID<=4, K<=0.3, Mg<=0.1, Na<=0.6) [RHS<=1]` | #6189, #6212 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6077 `Si <- (Ca<=1, K<=0.2, Mg<=0, Na<=0.3, Type<=0) [RHS<=1]` | #6136, #6217 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6094 `Si <- (K<=0.1, Na<=0, Type<=0) [RHS<=1]` | #6134, #6140 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6097 `Si <- (Al<=0.6, ID<=4, Mg<=0, Na<=0.4) [RHS<=1]` | #6183 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6103 `Si <- (Al<=0.1, ID<=1, Mg<=0.3, Na<=1.1) [RHS<=1]` | #6108, #6280 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 1 | #6104 `Si <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6267 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6114 `Si <- (Al<=0.2, ID<=9, Mg<=0, Na<=0.6) [RHS<=1]` | #6211, #6278 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6133 `Si <- (Al<=0, K<=0.1, Mg<=0.4, Na<=0.3, Type<=1) [RHS<=1]` | #6160 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6277 `Si <- (Al<=0, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=1]` | #6139 | condizione ridondante × 1 |
| RHS=Si, soglia 1 | #6172 `Si <- (Al<=0.2, Ca<=0, K<=0.3, Na<=0.1) [RHS<=1]` | #6193, #6234 | condizione ridondante × 2 |
| RHS=Si, soglia 1 | #6237 `Si <- (Ca<=1, ID<=12, K<=0.4, Mg<=0.4, Na<=0.3) [RHS<=1]` | #6252 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6286 `Si <- (Al<=0.1, Ca<=0, Mg<=0.6, Na<=0.3, Type<=0) [RHS<=0.9]` | #6288, #6289, #6290, #6323, #6401, #6495, #6496, #6497, #6498, #6500, #6501, #6503, #6511, #6512, #6515 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.9 | #6293 `Si <- (Al<=0, Mg<=0.4, Na<=0) [RHS<=0.9]` | #6370, #6523 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6294 `Si <- (Ca<=1, ID<=2, K<=0.2, Na<=0.3) [RHS<=0.9]` | #6484 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6295 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #6301, #6306, #6307, #6316, #6318 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.9 | #6560 `Si <- (Ca<=0, ID<=2, Na<=0.3) [RHS<=0.9]` | #6296, #6343, #6344, #6382, #6394, #6407, #6409, #6445, #6493, #6533, #6534, #6535, #6537, #6538 | condizione ridondante × 14 |
| RHS=Si, soglia 0.9 | #6298 `Si <- (Ca<=1, ID<=12, K<=0, Na<=0.1) [RHS<=0.9]` | #6311 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6300 `Si <- (Ca<=1, ID<=1, K<=0.3, Na<=0.3) [RHS<=0.9]` | #6317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6509 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #6302, #6478 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6506 `Si <- (ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.9]` | #6303, #6312, #6313, #6469, #6474 | condizione ridondante × 5 |
| RHS=Si, soglia 0.9 | #6304 `Si <- (Ca<=2, ID<=5, Mg<=0, Na<=0.1) [RHS<=0.9]` | #6314 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6510 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #6305, #6315, #6319 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #6308 `Si <- (ID<=12, K<=0, Mg<=0, Na<=0.4) [RHS<=0.9]` | #6450 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6309 `Si <- (ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.9]` | #6419, #6427 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6310 `Si <- (ID<=3, K<=0, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6420, #6431 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6337 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6350, #6356 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6376 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #6342, #6418, #6426 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6472 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.7) [RHS<=0.9]` | #6363, #6381, #6428, #6476, #6479, #6480, #6541, #6562 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.9 | #6364 `Si <- (Al<=0.2, ID<=10, K<=0.3, Mg<=0, Na<=0.6, Type<=0) [RHS<=0.9]` | #6513 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6368 `Si <- (Ba<=0, K<=0.1, Mg<=0, Na<=0.2, Type<=0) [RHS<=0.9]` | #6399, #6456, #6464, #6468, #6505, #6528 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.9 | #6373 `Si <- (Al<=0.8, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #6375, #6410 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #6374 `Si <- (Al<=0.2, Ca<=1, ID<=2, K<=0.1, Na<=0.4) [RHS<=0.9]` | #6415, #6417 | sbilanciata × 2 |
| RHS=Si, soglia 0.9 | #6387 `Si <- (Al<=0, Ca<=1, ID<=8, K<=0.3, Na<=0.5) [RHS<=0.9]` | #6421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6461 `Si <- (Al<=0.1, K<=0.3, Mg<=0, Na<=0.5, Type<=0) [RHS<=0.9]` | #6398, #6499, #6521, #6524, #6529 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6411 `Si <- (Al<=0.8, ID<=12, K<=0.3, Mg<=0, Na<=0.2) [RHS<=0.9]` | #6423 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6449 `Si <- (K<=0.1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #6440 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6446 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #6447, #6494 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #6454 `Si <- (K<=0, Mg<=0, Na<=0.2, Type<=4) [RHS<=0.9]` | #6489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #6507 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #6483, #6561 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #6536 `Si <- (Ca<=1, ID<=8, K<=0.2, Mg<=1.2, Na<=0.1) [RHS<=0.9]` | #6545 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6818 `Si <- (Al<=0, Ca<=0, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6570, #6683, #6756, #6758, #6759, #6761, #6777, #6849 | condizione ridondante × 8 |
| RHS=Si, soglia 0.8 | #6639 `Si <- (ID<=2, Na<=0) [RHS<=0.8]` | #6573, #6596, #6597, #6603, #6636, #6650, #6741, #6772, #6774, #6775 | condizione ridondante × 10 |
| RHS=Si, soglia 0.8 | #6574 `Si <- (Ca<=1, ID<=6, K<=0, Na<=0.1) [RHS<=0.8]` | #6600 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6773 `Si <- (ID<=2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6575, #6576, #6595, #6669, #6840, #6882 | condizione ridondante × 6 |
| RHS=Si, soglia 0.8 | #6589 `Si <- (ID<=5, K<=1.2, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.8]` | #6651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6590 `Si <- (Ca<=1, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.8]` | #6598 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6593 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6602, #6855 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6776 `Si <- (ID<=12, K<=0.1, Na<=0) [RHS<=0.8]` | #6594, #6601, #6677, #6779, #6846, #6847, #6869, #6885 | condizione ridondante × 8 |
| RHS=Si, soglia 0.8 | #6599 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6852 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6637 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #6626, #6694, #6721 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6628 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6627, #6634, #6770 | sbilanciata × 3 |
| RHS=Si, soglia 0.8 | #6629 `Si <- (Al<=0.1, Ba<=0, ID<=4, Mg<=0.2, Na<=0.5) [RHS<=0.8]` | #6708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6630 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #6804 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6638 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #6633 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6733 `Si <- (Al<=0, ID<=8, Mg<=0.1, Na<=0.6) [RHS<=0.8]` | #6658, #6665, #6739 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6666 `Si <- (Al<=0, Ca<=1, ID<=8, K<=0.1, Na<=0.5) [RHS<=0.8]` | #6697, #6704 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.8 | #6745 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6667, #6874 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6668 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #6702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6753 `Si <- (Ba<=0, Ca<=0, ID<=2, Na<=0.2) [RHS<=0.8]` | #6676, #6693, #6820, #6822, #6823, #6824, #6826, #6827, #6834, #6843 | condizione ridondante × 10 |
| RHS=Si, soglia 0.8 | #6754 `Si <- (Ba<=0, Ca<=3, ID<=3, Na<=0) [RHS<=0.8]` | #6691, #6723, #6835 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6692 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.2) [RHS<=0.8]` | #6836 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6743 `Si <- (Al<=0, ID<=8, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #6695 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6699 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #6790 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6700 `Si <- (Al<=0.1, ID<=12, K<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #6703, #6782, #6783, #6784, #6785, #6799, #6802 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6747 `Si <- (Al<=0, ID<=6, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #6710, #6749, #6750 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6718 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #6788 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6722 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #6795 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6732 `Si <- (Al<=0.1, ID<=12, Mg<=0, Na<=0.5) [RHS<=0.8]` | #6724, #6792, #6805 | condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6727 `Si <- (Ba<=0, ID<=3, K<=0.2, Mg<=0.4, Na<=0.2) [RHS<=0.8]` | #6798 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6728 `Si <- (Ba<=0, ID<=8, K<=0.2, Mg<=0.3, Na<=0.2) [RHS<=0.8]` | #6789 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6884 `Si <- (Ca<=1, ID<=1, Na<=0.1) [RHS<=0.8]` | #6729, #6755 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #6735 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #6881 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6736 `Si <- (Al<=0.1, ID<=11, Mg<=0, Na<=0.6) [RHS<=0.8]` | #6793 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6738 `Si <- (Al<=0, ID<=4, Mg<=0.6, Na<=0.6) [RHS<=0.8]` | #6740, #6746, #6866, #6875, #6876, #6880 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=Si, soglia 0.8 | #6742 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #6868 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6744 `Si <- (Al<=0.1, ID<=8, Mg<=0.1, Na<=0.3) [RHS<=0.8]` | #6877, #6879 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #6771 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #6872 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #6796 `Si <- (Al<=0.2, Ba<=0, ID<=2, K<=0.1, Mg<=0.4, Na<=0.4) [RHS<=0.8]` | #6797, #6839 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.7 | #6886 `Si <- (Al<=0.2, ID<=9, Na<=0) [RHS<=0.7]` | #6910, #6912, #6944, #6959, #6961, #6974, #6975 | condizione ridondante × 7 |
| RHS=Si, soglia 0.7 | #6887 `Si <- (Al<=0.1, ID<=12, Na<=0) [RHS<=0.7]` | #6951 | condizione ridondante × 1 |
| RHS=Si, soglia 0.7 | #6888 `Si <- (ID<=3, Mg<=0, Na<=0.1) [RHS<=0.7]` | #6890, #6895 | condizione ridondante × 2 |
| RHS=Si, soglia 0.7 | #6925 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #6945 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #6940 `Si <- (Al<=0.1, ID<=1, K<=0, Mg<=0.3, Na<=0.9) [RHS<=0.7]` | #6948, #6949 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.6 | #6979 `Si <- (Al<=0.2, ID<=4, Na<=0) [RHS<=0.6]` | #6982, #6983, #6986, #6990, #6997, #7034, #7040, #7047 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.6 | #6981 `Si <- (ID<=2, Mg<=0, Na<=0.1) [RHS<=0.6]` | #6988, #6996 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #7006 `Si <- (Ba<=0, ID<=9, K<=0.1, Na<=0) [RHS<=0.6]` | #6994, #6998, #7001, #7002, #7004, #7008, #7009, #7010, #7011, #7012, #7013, #7016, #7021, #7025, #7026, #7030, #7035, #7049 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Si, soglia 0.6 | #7007 `Si <- (Al<=0.1, ID<=12, K<=1.2, Na<=0) [RHS<=0.6]` | #7015, #7018, #7020, #7031, #7032, #7046, #7048, #7054 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.5 | #7075 `Si <- (Al<=0.2, Ba<=0, ID<=10, Mg<=0.4, Na<=0) [RHS<=0.5]` | #7062, #7063, #7091, #7109, #7113, #7121, #7127, #7140 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Si, soglia 0.5 | #7083 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #7068, #7079, #7102, #7108, #7143, #7153 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #7074 `Si <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.1, Na<=0) [RHS<=0.5]` | #7096, #7105, #7134 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.5 | #7076 `Si <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.2, Na<=0) [RHS<=0.5]` | #7114, #7115, #7138 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.5 | #7128 `Si <- (Al<=0.1, ID<=1, K<=0.2, Mg<=0.9, Na<=0.2) [RHS<=0.5]` | #7156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.4 | #7181 `Si <- (Al<=0.2, Ca<=4, ID<=2, Na<=0) [RHS<=0.4]` | #7169, #7173, #7178, #7182, #7183, #7189, #7190, #7193, #7194, #7197, #7198, #7199, #7200, #7204, #7206, #7207 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.4 | #7174 `Si <- (Al<=0.1, ID<=9, K<=1.2, Mg<=0.3, Na<=0) [RHS<=0.4]` | #7184, #7191 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.3 | #7214 `Si <- (Al<=0.2, ID<=1, Na<=0) [RHS<=0.3]` | #7215, #7222, #7225, #7226, #7236, #7239, #7241, #7243 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.3 | #7238 `Si <- (Al<=0, ID<=8, Mg<=0.4, Na<=0) [RHS<=0.3]` | #7217 | condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7250 `K <- (Al<=0.8, ID<=3, Na<=0.4) [RHS<=1.2]` | #7278, #7292, #7303 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #7282 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.5) [RHS<=1.2]` | #7251, #7270, #7276, #7304 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 1.2 | #7253 `K <- (Al<=0.7, ID<=9, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1.2]` | #7256, #7265, #7277 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7255 `K <- (Al<=0.5, Na<=1.2, Si<=0) [RHS<=1.2]` | #7259, #7264 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.2 | #7260 `K <- (Al<=0.6, Ca<=3, Si<=0) [RHS<=1.2]` | #7263, #7275, #7297 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.2 | #7283 `K <- (Ba<=1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1.2]` | #7261, #7273, #7286, #7288, #7299, #7300 | condizione ridondante × 6 |
| RHS=K, soglia 1.2 | #7262 `K <- (Al<=0.8, Mg<=0.2, Si<=0) [RHS<=1.2]` | #7290, #7296 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.2 | #7301 `K <- (Ca<=1, Na<=0.9, Si<=1) [RHS<=1.2]` | #7267, #7268, #7269 | condizione ridondante × 3 |
| RHS=K, soglia 1.2 | #7284 `K <- (Ba<=1, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1.2]` | #7285, #7287, #7298 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7305 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=1.1]` | #7367 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7355 `K <- (Al<=0.5, Ca<=3, Na<=0.2, Si<=0.2, Type<=5) [RHS<=1.1]` | #7306, #7352, #7381, #7382 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7307 `K <- (Al<=0.1, Na<=0.1, Si<=0.5) [RHS<=1.1]` | #7346 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7308 `K <- (Al<=0.2, Na<=1.2, Si<=0) [RHS<=1.1]` | #7315, #7317, #7318, #7319, #7327, #7424 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7309 `K <- (Al<=0.5, Na<=0.1, Si<=0.4) [RHS<=1.1]` | #7314, #7334, #7336, #7404, #7425, #7429 | condizione ridondante × 6 |
| RHS=K, soglia 1.1 | #7416 `K <- (Ba<=0, Ca<=4, Si<=0.1) [RHS<=1.1]` | #7311, #7380, #7387 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #7412 `K <- (Ba<=0, Ca<=2, Na<=1.1, Si<=1) [RHS<=1.1]` | #7313, #7322, #7324, #7342, #7366, #7369, #7370, #7384, #7389 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7316 `K <- (Al<=0.3, Ca<=1, Si<=0.9) [RHS<=1.1]` | #7401 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7413 `K <- (Ba<=0, Ca<=2, Na<=0.4, Si<=1.2) [RHS<=1.1]` | #7320, #7392, #7414 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7359 `K <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=1.1]` | #7321, #7326, #7345, #7390, #7391 | condizione ridondante × 5 |
| RHS=K, soglia 1.1 | #7325 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=1.2, Type<=1) [RHS<=1.1]` | #7323, #7376 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7364 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1.1]` | #7328, #7344, #7365, #7377, #7379, #7385 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1.1 | #7329 `K <- (Al<=0.2, Ca<=3, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7427 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7422 `K <- (Al<=0.1, Mg<=1, Na<=0.4, Si<=0.6) [RHS<=1.1]` | #7330, #7420, #7423 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7331 `K <- (Al<=0.2, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=1.1]` | #7426, #7428 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 1.1 | #7332 `K <- (Al<=0.3, Ca<=2, Na<=0.5, Si<=0.1) [RHS<=1.1]` | #7347, #7421 | condizione ridondante × 2 |
| RHS=K, soglia 1.1 | #7335 `K <- (Al<=0.5, Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7333, #7415 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7337 `K <- (Al<=0.6, Mg<=0.7, Na<=0.3, Si<=0, Type<=5) [RHS<=1.1]` | #7354 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7338 `K <- (Al<=0.6, Mg<=0.5, Na<=0.4, Si<=0, Type<=5) [RHS<=1.1]` | #7419 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7362 `K <- (Al<=0, Mg<=1.2, Na<=0.5) [RHS<=1.1]` | #7341 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7348 `K <- (Al<=0.5, Ca<=3, Mg<=0.5, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7349 `K <- (Al<=0.4, Ca<=3, Mg<=1.2, Na<=0.2, Si<=0.3, Type<=5) [RHS<=1.1]` | #7350, #7399, #7400 | sbilanciata × 3 |
| RHS=K, soglia 1.1 | #7353 `K <- (Al<=0.5, Ca<=3, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1.1]` | #7383 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1.1 | #7388 `K <- (Ba<=0, Na<=0.1, Si<=1) [RHS<=1.1]` | #7356, #7395, #7405 | condizione ridondante × 3 |
| RHS=K, soglia 1.1 | #7411 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2) [RHS<=1.1]` | #7360, #7406 | sbilanciata × 2 |
| RHS=K, soglia 1.1 | #7410 `K <- (Ba<=0, Ca<=2, Na<=1.2, Si<=0.6) [RHS<=1.1]` | #7363, #7372 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7432 `K <- (Al<=0, Na<=0.1) [RHS<=1.1]` | #7373 | condizione ridondante × 1 |
| RHS=K, soglia 1.1 | #7418 `K <- (Ca<=1, Na<=0.9, Si<=0.9) [RHS<=1.1]` | #7409 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7474 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=1.2) [RHS<=1]` | #7433, #7434, #7498, #7515, #7516, #7548, #7565, #7568, #7578, #7583 | condizione ridondante × 7; sbilanciata × 3 |
| RHS=K, soglia 1 | #7446 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.8) [RHS<=1]` | #7435, #7454, #7520, #7530, #7532, #7535, #7540, #7542, #7546, #7569 | condizione ridondante × 10 |
| RHS=K, soglia 1 | #7587 `K <- (Ba<=0, Mg<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #7436, #7463, #7528, #7560, #7586 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 1 | #7437 `K <- (Al<=0.5, Ba<=0, Mg<=1.2, Type<=1) [RHS<=1]` | #7488, #7489, #7490, #7529, #7550, #7551, #7552, #7553, #7554 | condizione ridondante × 9 |
| RHS=K, soglia 1 | #7594 `K <- (Ca<=1, ID<=12, Na<=0.9) [RHS<=1]` | #7438, #7471, #7475, #7584 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #7527 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.4, Type<=3) [RHS<=1]` | #7439, #7536, #7556 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 1 | #7513 `K <- (Ca<=1, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7440, #7470, #7482, #7494, #7547, #7561, #7563, #7575 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 1 | #7441 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.3, Type<=2) [RHS<=1]` | #7491 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7543 `K <- (Ba<=0, Na<=0, Si<=1.2) [RHS<=1]` | #7442, #7447 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7537 `K <- (Ca<=1, Mg<=1.2, Na<=1.2, Type<=1) [RHS<=1]` | #7443, #7444 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7445 `K <- (Ba<=0, Ca<=2, Mg<=0.7, Na<=0.2) [RHS<=1]` | #7519 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7472 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=1.2) [RHS<=1]` | #7448, #7499, #7501, #7566 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 1 | #7449 `K <- (Al<=0.3, Ca<=1, Si<=0.6) [RHS<=1]` | #7479, #7480 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7512 `K <- (Ca<=0, Si<=1.1) [RHS<=1]` | #7451, #7581 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7511 `K <- (Ca<=1, Si<=0.4) [RHS<=1]` | #7452 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7504 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.8) [RHS<=1]` | #7453 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7531 `K <- (Ba<=0, Ca<=6, Mg<=0.6, Na<=1.2, Si<=0.6) [RHS<=1]` | #7455, #7534 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7505 `K <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=1]` | #7456, #7466 | condizione ridondante × 2 |
| RHS=K, soglia 1 | #7508 `K <- (Ba<=0, Mg<=0.6, Na<=1.2, Si<=0.2) [RHS<=1]` | #7457, #7467, #7469, #7538, #7545 | condizione ridondante × 5 |
| RHS=K, soglia 1 | #7589 `K <- (Ca<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #7459 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7562 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=3) [RHS<=1]` | #7460 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7506 `K <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=1) [RHS<=1]` | #7461, #7486, #7487, #7509, #7555, #7557 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 1 | #7585 `K <- (Ba<=1, Ca<=1, Si<=1.2, Type<=0) [RHS<=1]` | #7462 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7473 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=1.2) [RHS<=1]` | #7476, #7500, #7514, #7517, #7567 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 1 | #7523 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=1) [RHS<=1]` | #7477, #7521, #7524, #7541 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=K, soglia 1 | #7570 `K <- (Al<=0.1, Ba<=1, Ca<=1, Si<=1.2) [RHS<=1]` | #7481 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7483 `K <- (Al<=1.2, Ba<=0, Ca<=1, Na<=1, Si<=1.2) [RHS<=1]` | #7484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7485 `K <- (Ca<=0, ID<=12, Si<=1.2) [RHS<=1]` | #7595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7576 `K <- (Ba<=0, Ca<=3, Na<=0.1, Si<=0.7) [RHS<=1]` | #7495, #7503 | sbilanciata × 2 |
| RHS=K, soglia 1 | #7496 `K <- (Ba<=0, Na<=0.4, Si<=0.2, Type<=3) [RHS<=1]` | #7539 | condizione ridondante × 1 |
| RHS=K, soglia 1 | #7549 `K <- (Al<=0.4, Ca<=1, ID<=11) [RHS<=1]` | #7502, #7510, #7577, #7582 | condizione ridondante × 4 |
| RHS=K, soglia 1 | #7522 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #7572 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7558 `K <- (Ca<=0, Na<=1.2, Type<=2) [RHS<=1]` | #7526, #7559, #7573 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7564 `K <- (Al<=0.3, Ca<=1, Si<=1.2, Type<=4) [RHS<=1]` | #7571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 1 | #7591 `K <- (Ca<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #7579, #7588 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7666 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Si<=1) [RHS<=0.9]` | #7596, #7646, #7648, #7668, #7672, #7680, #7696, #7726 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7667 `K <- (Al<=0.5, Ba<=0, Mg<=0.6, Si<=0.9) [RHS<=0.9]` | #7597, #7671, #7673, #7682, #7697, #7698, #7699, #7702 | condizione ridondante × 8 |
| RHS=K, soglia 0.9 | #7639 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.1, Si<=1.1) [RHS<=0.9]` | #7598, #7642, #7679, #7694 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7600 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.9]` | #7709, #7710 | condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7631 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #7601, #7689, #7748, #7752 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7684 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #7602, #7607, #7608, #7609, #7612, #7614, #7624, #7634, #7636, #7637, #7638, #7652, #7653, #7654, #7655, #7686, #7688, #7713, #7714, #7715, #7717, #7736, #7737, #7739, #7742, #7743, #7744, #7755, #7756 | condizione ridondante × 28; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7603 `K <- (Al<=1.2, Ba<=0, Ca<=2, Na<=0.2, Type<=2) [RHS<=0.9]` | #7677 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7610 `K <- (Ba<=2, Ca<=1, Na<=0.8, Type<=1) [RHS<=0.9]` | #7615, #7617, #7687 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7708 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #7611, #7663, #7664, #7690, #7691, #7720, #7750 | condizione ridondante × 7 |
| RHS=K, soglia 0.9 | #7723 `K <- (Al<=0.7, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.9]` | #7613, #7657, #7712, #7718, #7721, #7727, #7732, #7738 | sbilanciata × 8 |
| RHS=K, soglia 0.9 | #7616 `K <- (Al<=1.2, Ca<=1, Mg<=0.2, Si<=1, Type<=1) [RHS<=0.9]` | #7629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7618 `K <- (Al<=0.5, Ca<=0, Si<=1.2) [RHS<=0.9]` | #7661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7751 `K <- (Ba<=0, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=0.9]` | #7619, #7620, #7625, #7626, #7747 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7734 `K <- (Al<=1.2, Ba<=0, Ca<=0, Mg<=0.7) [RHS<=0.9]` | #7622 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7707 `K <- (Ca<=0, Na<=1.2, Type<=0) [RHS<=0.9]` | #7623, #7692, #7746 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7627 `K <- (Ba<=0, Ca<=2, Na<=1, Si<=1.2, Type<=0) [RHS<=0.9]` | #7676 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7630 `K <- (Al<=0.4, Ba<=0, Ca<=1, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7628, #7635 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7741 `K <- (Ba<=2, Ca<=1, Na<=0.8, Si<=0.6) [RHS<=0.9]` | #7632, #7640, #7641 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7645 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Na<=1.1, Type<=1) [RHS<=0.9]` | #7643, #7683 | sbilanciata × 2 |
| RHS=K, soglia 0.9 | #7644 `K <- (Al<=0.8, Ba<=0, Mg<=1.2, Na<=1, Type<=1) [RHS<=0.9]` | #7701 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7665 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7647, #7670, #7681, #7729 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7650 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.6, Type<=4) [RHS<=0.9]` | #7649, #7678, #7703, #7705 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #7656 `K <- (Al<=0.3, Ca<=1, Mg<=1.2, Si<=1) [RHS<=0.9]` | #7719, #7722, #7730, #7731 | sbilanciata × 4 |
| RHS=K, soglia 0.9 | #7685 `K <- (Ca<=0, Mg<=1.2, Na<=1.2) [RHS<=0.9]` | #7662, #7706 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #7669 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.6) [RHS<=0.9]` | #7711 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7700 `K <- (Al<=0.5, Ca<=0, Mg<=0.7) [RHS<=0.9]` | #7735 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #7716 `K <- (Ca<=1, Na<=0.6, Si<=1.2, Type<=4) [RHS<=0.9]` | #7740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7724 `K <- (Al<=1.2, Ca<=1, Si<=0.4, Type<=4) [RHS<=0.9]` | #7733 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #7725 `K <- (Al<=0.5, Ca<=5, Si<=0, Type<=4) [RHS<=0.9]` | #7749, #7753 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7759 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #8156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7935 `K <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=0.8]` | #7761, #7762, #7957, #7958, #7969, #7971 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7930 `K <- (Ba<=0, Mg<=0.4, Na<=1.2, Si<=0.2) [RHS<=0.8]` | #7763, #7981, #8030, #8099 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7951 `K <- (Al<=0.7, Ba<=0, Mg<=0.6, Si<=0.3) [RHS<=0.8]` | #7765, #7980, #8078 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7798 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #7766, #7880, #7894, #7934, #7966, #8000, #8003 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7890 `K <- (Al<=1.1, Ba<=0, Mg<=1.2, Na<=0.1, Type<=5) [RHS<=0.8]` | #7767, #7789, #7869, #7874, #8004, #8026, #8033 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8089 `K <- (Al<=0.6, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.8]` | #7768, #7871, #7873 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7769 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.3) [RHS<=0.8]` | #7972 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7771 `K <- (Al<=1.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #7790, #7830, #7889, #7900, #7931 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #8065 `K <- (Ba<=0, Ca<=1, ID<=7) [RHS<=0.8]` | #7772, #7812, #7840, #7843, #7850, #7912, #7915, #7918, #7985, #8045, #8091, #8131 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #7844 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.8]` | #7773, #7987, #7989, #7990, #8044, #8115, #8116 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7774 `K <- (Ba<=0, ID<=12, Mg<=1.2, Si<=0.9) [RHS<=0.8]` | #7914, #7919, #7920, #7986, #8046, #8051, #8062, #8063, #8092, #8093, #8097, #8098 | condizione ridondante × 12 |
| RHS=K, soglia 0.8 | #7777 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.8]` | #8038, #8137 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7876 `K <- (Ca<=0, ID<=12, Si<=1) [RHS<=0.8]` | #7778, #7877, #7927, #7940, #7941, #8054, #8057, #8058, #8117, #8127, #8130, #8132, #8154 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.8 | #8118 `K <- (Ca<=1, ID<=12, Mg<=0.2, Si<=1.2) [RHS<=0.8]` | #7779, #7781, #8134 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8155 `K <- (Ca<=1, ID<=12, Na<=0.8) [RHS<=0.8]` | #7780, #7837, #7865, #7878, #7904, #8119 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7906 `K <- (Ba<=0, Na<=1, Si<=0.1, Type<=2) [RHS<=0.8]` | #7782, #7836, #7908, #8028, #8039 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7783 `K <- (Al<=1.1, Ba<=0, Si<=0) [RHS<=0.8]` | #7936, #8041 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7800 `K <- (Ba<=0, Ca<=2, Mg<=0.6, Na<=0.2) [RHS<=0.8]` | #7784, #7787, #7829, #7888, #7893, #7996 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #8100 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=1.2) [RHS<=0.8]` | #7785, #7792 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7786 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=2) [RHS<=0.8]` | #7974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7998 `K <- (Al<=0.8, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #7788, #8074 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8018 `K <- (Ca<=1, Mg<=1.2, Na<=0.5) [RHS<=0.8]` | #7791, #7794, #7795, #8080, #8109 | condizione ridondante × 5 |
| RHS=K, soglia 0.8 | #7819 `K <- (Al<=0, Ca<=1, Si<=1.2) [RHS<=0.8]` | #7793, #7858, #7956 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7796 `K <- (Ba<=0, Ca<=2, Na<=0.4, Type<=0) [RHS<=0.8]` | #7824 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7797 `K <- (Ba<=2, Ca<=1, Na<=0, Type<=2) [RHS<=0.8]` | #8088 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7799 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #7828, #7964, #7965, #7967, #7968, #7975, #7978, #7979, #8001, #8002, #8016, #8017, #8040 | condizione ridondante × 13 |
| RHS=K, soglia 0.8 | #7801 `K <- (Al<=1.1, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.8]` | #8149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7815 `K <- (Ba<=0, ID<=4, Si<=0.7) [RHS<=0.8]` | #7802, #8037, #8150 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7803 `K <- (Al<=1.2, Ba<=1, ID<=3, Na<=0.1) [RHS<=0.8]` | #7851 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7916 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #7804, #7982 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8021 `K <- (Ca<=1, Mg<=0.5, Na<=1, Type<=1) [RHS<=0.8]` | #7807, #7809, #7810 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8022 `K <- (Ca<=1, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=0.8]` | #7808 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7845 `K <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.8]` | #7811, #7988 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7814 `K <- (Ba<=0, ID<=2, Si<=1.2) [RHS<=0.8]` | #7813, #7846, #8036 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7816 `K <- (Ba<=0, ID<=7, Si<=0.2) [RHS<=0.8]` | #8151 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7817 `K <- (Al<=0.5, Ca<=2, Si<=0) [RHS<=0.8]` | #8082, #8086, #8087 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7835 `K <- (Ba<=0, Ca<=2, Na<=0.5, Si<=1.2, Type<=0) [RHS<=0.8]` | #7820, #7995 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8135 `K <- (Ba<=0, Mg<=0.5, Si<=0.9, Type<=0) [RHS<=0.8]` | #7821, #7825, #7827 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8136 `K <- (Ba<=0, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=0.8]` | #7822, #8139 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7823 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2, Type<=0) [RHS<=0.8]` | #7883 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7886 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.1, Type<=1) [RHS<=0.8]` | #7826, #7898, #7963, #7993, #8015, #8069, #8070 | sbilanciata × 3; condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8138 `K <- (Ba<=0, Mg<=0.2, Si<=1, Type<=0) [RHS<=0.8]` | #7831, #7833, #7875 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8025 `K <- (Ca<=1, Mg<=0.2, Si<=1.2, Type<=0) [RHS<=0.8]` | #7832 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7838 `K <- (Ba<=0, Ca<=2, ID<=12, Si<=0.6) [RHS<=0.8]` | #7913, #8049 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7839 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #7841, #7847, #7853, #8095, #8096 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7842 `K <- (Al<=0.4, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.8]` | #7944, #8050, #8060, #8061 | condizione ridondante × 4 |
| RHS=K, soglia 0.8 | #7849 `K <- (Ba<=0, Ca<=2, ID<=10, Na<=0.5) [RHS<=0.8]` | #7991 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8158 `K <- (Ca<=1, ID<=8, Na<=0.9) [RHS<=0.8]` | #7852, #7879, #8157 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8020 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #7854, #8104, #8105, #8120, #8121, #8143, #8144 | condizione ridondante × 7 |
| RHS=K, soglia 0.8 | #7855 `K <- (Ba<=0, Si<=0.1, Type<=0) [RHS<=0.8]` | #7911 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7856 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7860, #7905, #8035 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8079 `K <- (Ca<=1, Na<=0.5, Si<=0.5, Type<=4) [RHS<=0.8]` | #7859, #8110 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7928 `K <- (Al<=0.4, Ca<=1, ID<=12, Na<=1) [RHS<=0.8]` | #7861, #7862, #7929, #7937, #7939, #8043, #8133 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7922 `K <- (Al<=0.5, ID<=12, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7863, #7864, #7923, #8094, #8153 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7870 `K <- (Al<=1.2, Ba<=0, Ca<=3, Na<=0.1, Si<=0.8) [RHS<=0.8]` | #8027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7933 `K <- (Ba<=0, Mg<=0.4, Na<=0.6, Si<=1) [RHS<=0.8]` | #7881, #7960, #7999, #8013, #8072, #8073 | condizione ridondante × 6 |
| RHS=K, soglia 0.8 | #7887 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.1, Type<=1) [RHS<=0.8]` | #7882, #8011 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7932 `K <- (Ba<=0, Mg<=0.1, Na<=0.6, Si<=1.2) [RHS<=0.8]` | #7884 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7994 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=1, Type<=1) [RHS<=0.8]` | #7885, #8067 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7891 `K <- (Al<=0.4, Ba<=0, Mg<=0.8, Na<=0.5, Type<=4) [RHS<=0.8]` | #7970, #8005 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7892 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.5, Type<=4) [RHS<=0.8]` | #7959, #8006 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7948 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Si<=1) [RHS<=0.8]` | #7895, #7961, #8014 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7949 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Si<=1) [RHS<=0.8]` | #7896, #8008, #8010 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #7899 `K <- (Al<=1.1, Ba<=0, Mg<=0.1, Na<=1, Type<=1) [RHS<=0.8]` | #7897, #7962, #7977, #8068, #8071 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7901 `K <- (Al<=0.7, Na<=0.1, Si<=0.5, Type<=0) [RHS<=0.8]` | #7909, #8081 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #7902 `K <- (Al<=0.8, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.8]` | #7910 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7907 `K <- (Ba<=0, Na<=0.1, Si<=1.2, Type<=0) [RHS<=0.8]` | #8032 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8052 `K <- (Al<=0.2, Ca<=1, ID<=9) [RHS<=0.8]` | #7924, #7925 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8053 `K <- (Al<=0.1, Ca<=1, ID<=11) [RHS<=0.8]` | #7926, #7938 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #7943 `K <- (Ca<=1, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8085, #8124 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #7945 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.6) [RHS<=0.8]` | #7984 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7946 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=1.2) [RHS<=0.8]` | #8077 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #7947 `K <- (Al<=0.4, Ba<=0, Mg<=1.2, Si<=0.3) [RHS<=0.8]` | #8103 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #7950 `K <- (Al<=0.5, Ba<=0, Mg<=0.5, Si<=0.9) [RHS<=0.8]` | #7976, #8007, #8009 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #8084 `K <- (Al<=0.2, Ca<=1, Si<=1.1, Type<=4) [RHS<=0.8]` | #7953, #8102 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #7954 `K <- (Al<=0.1, Ca<=1, Na<=1.2, Type<=3) [RHS<=0.8]` | #7955, #8083 | sbilanciata × 2 |
| RHS=K, soglia 0.8 | #8147 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.5) [RHS<=0.8]` | #7973, #8146 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8019 `K <- (Ca<=0, Mg<=0.5, Na<=1.2) [RHS<=0.8]` | #8042, #8108 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8023 `K <- (Al<=0.4, Ca<=1, Mg<=0.5, Type<=0) [RHS<=0.8]` | #8024 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8125 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=9) [RHS<=0.8]` | #8047, #8048 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8055 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #8114 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8076 `K <- (Ca<=0, Na<=0.5, Type<=3) [RHS<=0.8]` | #8140 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #8122 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2) [RHS<=0.8]` | #8106, #8145 | condizione ridondante × 2 |
| RHS=K, soglia 0.8 | #8141 `K <- (Ca<=1, Na<=0.4, Si<=0.9) [RHS<=0.8]` | #8111 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #8129 `K <- (Al<=1, Ba<=1, Ca<=1, ID<=4) [RHS<=0.8]` | #8113 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8705 `K <- (Al<=0.6, Ba<=2, Ca<=1, Fe<=0, Si<=0.3) [RHS<=0.7]` | #8159, #8244, #8279, #8513, #8619, #8630, #8631, #8706, #8708 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8160 `K <- (Ba<=0, Ca<=2, Fe<=0, ID<=5, Si<=0.9) [RHS<=0.7]` | #8234, #8304, #8383, #8556 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8199 `K <- (Ca<=1, Fe<=0, ID<=6, Si<=0.9) [RHS<=0.7]` | #8161, #8165, #8167, #8235, #8381, #8557, #8574 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8391 `K <- (Ba<=0, Ca<=1, Fe<=0, ID<=4) [RHS<=0.7]` | #8162, #8166, #8200, #8236, #8301, #8303, #8310, #8382, #8385, #8396, #8472, #8655 | condizione ridondante × 10; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8163 `K <- (Al<=0.2, Ca<=1, Fe<=0, ID<=12, Si<=1.1) [RHS<=0.7]` | #8169, #8555, #8558 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8164 `K <- (Al<=1.1, Ca<=1, Fe<=0, ID<=12, Si<=0.4) [RHS<=0.7]` | #8440 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8358 `K <- (Ca<=2, ID<=12, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8175, #8176, #8346, #8452, #8469, #8476, #8659 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8345 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8177, #8453 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8357 `K <- (Ca<=2, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8178, #8347, #8451, #8468, #8477, #8561, #8660 | condizione ridondante × 7 |
| RHS=K, soglia 0.7 | #8179 `K <- (Al<=0.5, ID<=12, Mg<=0.9, Na<=0.5, Si<=0.1) [RHS<=0.7]` | #8348 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8420 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #8180, #8370 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8263 `K <- (Ba<=0, Ca<=2, ID<=3, Mg<=0.7) [RHS<=0.7]` | #8182, #8294, #8406, #8439, #8479 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8183 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #8190, #8292, #8362, #8456, #8459, #8460, #8566, #8618, #8656, #8658, #8668, #8734 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8290 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.7]` | #8184, #8192, #8212, #8239, #8667, #8733 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8299 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #8185, #8211, #8224, #8225, #8240, #8264, #8296, #8360, #8407, #8431, #8438, #8455, #8475, #8495, #8520, #8564, #8612, #8617, #8669, #8713, #8735 | condizione ridondante × 16; sbilanciata × 5 |
| RHS=K, soglia 0.7 | #8261 `K <- (Ba<=0, ID<=12, Si<=0.1) [RHS<=0.7]` | #8186, #8593 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8189 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Si<=0.8) [RHS<=0.7]` | #8187, #8461 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8188 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=0.7]` | #8624 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8467 `K <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8191, #8197, #8238, #8367, #8661 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8193 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #8282, #8600, #8604 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8194 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8229, #8636 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8195 `K <- (Al<=1, Ba<=0, Mg<=0.1, Type<=0) [RHS<=0.7]` | #8603 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8196 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Type<=1) [RHS<=0.7]` | #8398 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8719 `K <- (Ca<=1, ID<=4, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8203, #8416, #8664, #8696 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8620 `K <- (Al<=0.2, Ca<=0, ID<=11) [RHS<=0.7]` | #8204, #8205, #8206, #8207, #8208, #8288, #8300, #8334, #8341, #8342, #8343, #8351, #8352, #8413, #8414, #8489, #8490, #8491, #8504, #8506, #8516, #8521, #8559, #8577, #8611, #8622, #8666, #8693, #8695, #8717, #8730, #8731, #8732, #8750, #8759 | condizione ridondante × 33; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8209 `K <- (Al<=1, Ba<=0, ID<=6, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8518, #8563, #8567 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8289 `K <- (Al<=0.5, Ba<=0, ID<=8, Mg<=0.2) [RHS<=0.7]` | #8210, #8562 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8418 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #8213, #8417, #8560 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8298 `K <- (Ba<=0, Ca<=2, ID<=2, Na<=1.1) [RHS<=0.7]` | #8214, #8223, #8265, #8297, #8458, #8494, #8499, #8565, #8728, #8751 | condizione ridondante × 6; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8220 `K <- (Al<=0.6, Ba<=0, Si<=0) [RHS<=0.7]` | #8215, #8483, #8487, #8536, #8606, #8652, #8676, #8677, #8691, #8711, #8740, #8762 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8582 `K <- (Ba<=0, Mg<=0.4, Si<=0.1) [RHS<=0.7]` | #8216, #8277, #8285, #8349, #8484, #8533, #8601, #8634, #8662, #8737, #8766 | condizione ridondante × 11 |
| RHS=K, soglia 0.7 | #8597 `K <- (Al<=1.1, Ba<=0, Mg<=0.2, Si<=0.8, Type<=0) [RHS<=0.7]` | #8217 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8269 `K <- (Al<=0.3, Ca<=0, Si<=0.3) [RHS<=0.7]` | #8219, #8247, #8270, #8312, #8313, #8581, #8742 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #8498 `K <- (Ba<=0, ID<=6, Si<=0.2, Type<=0) [RHS<=0.7]` | #8222, #8474, #8492, #8493, #8753 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8226 `K <- (Al<=0.2, Ba<=0, ID<=7, Na<=1.1, Si<=0.2) [RHS<=0.7]` | #8227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8654 `K <- (Al<=0.1, Ca<=1, Si<=1.2, Type<=0) [RHS<=0.7]` | #8228 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8689 `K <- (Al<=0.1, Ba<=0, Ca<=2, Si<=0.5) [RHS<=0.7]` | #8231 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8578 `K <- (Al<=0.1, Ca<=1, Fe<=0, Si<=0.6) [RHS<=0.7]` | #8241, #8701, #8704 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8702 `K <- (Al<=0.2, Ba<=1, Ca<=1, Fe<=0, Si<=0.7) [RHS<=0.7]` | #8242, #8628, #8703, #8707 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8243 `K <- (Al<=0.2, Ca<=1, Fe<=0, Si<=1.1, Type<=1) [RHS<=0.7]` | #8629 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8248 `K <- (Ca<=1, Mg<=1.2, Na<=1.1, Si<=0.3) [RHS<=0.7]` | #8254, #8422, #8639, #8709 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8249 `K <- (Ca<=1, Mg<=0.2, Na<=1.1, Si<=0.5) [RHS<=0.7]` | #8255, #8258, #8698, #8748 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8250 `K <- (Ca<=1, Mg<=0.5, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8256, #8449, #8749 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8741 `K <- (Ca<=0, Na<=0.4, Si<=1.2) [RHS<=0.7]` | #8251, #8316, #8317, #8322, #8638, #8721, #8744 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8252 `K <- (Ca<=1, Mg<=0.2, Na<=0.8, Si<=0.9) [RHS<=0.7]` | #8302, #8607, #8697, #8746, #8747 | condizione ridondante × 5 |
| RHS=K, soglia 0.7 | #8640 `K <- (Ca<=1, Na<=0.5, Si<=0.4, Type<=4) [RHS<=0.7]` | #8253, #8315, #8710 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8257 `K <- (Al<=1, Ca<=1, Mg<=0.2, Si<=1.2, Type<=0) [RHS<=0.7]` | #8281 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8512 `K <- (Ca<=2, Mg<=1.2, Si<=0) [RHS<=0.7]` | #8259, #8321, #8404, #8428, #8635, #8637, #8642, #8650, #8653, #8712, #8745 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8260 `K <- (Ba<=0, ID<=1, Si<=1.2) [RHS<=0.7]` | #8408, #8626 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8266 `K <- (Al<=0, Ca<=1, Si<=0.7) [RHS<=0.7]` | #8318, #8319, #8378, #8419, #8610, #8643, #8683, #8688 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8267 `K <- (Al<=0.1, Ca<=1, Si<=0.5) [RHS<=0.7]` | #8311 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8268 `K <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0.7]` | #8320 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8480 `K <- (Ba<=0, Mg<=0.2, Na<=0.6, Si<=0.8) [RHS<=0.7]` | #8272, #8523, #8526, #8544 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8531 `K <- (Al<=0.7, Ba<=0, Mg<=0.5, Si<=0.4) [RHS<=0.7]` | #8273, #8481, #8524, #8541, #8546, #8552, #8553 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8274 `K <- (Ba<=0, Mg<=1.2, Na<=1.1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8286, #8596, #8632 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8275 `K <- (Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4, Type<=0) [RHS<=0.7]` | #8284 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8276 `K <- (Ba<=0, Mg<=0.5, Na<=1.1, Si<=0.4, Type<=0) [RHS<=0.7]` | #8599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8641 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #8278, #8421, #8426, #8427, #8675, #8700 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8510 `K <- (Ca<=0, Mg<=0.5, Si<=1.2) [RHS<=0.7]` | #8283, #8448, #8580, #8583, #8608, #8722, #8761 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8287 `K <- (Ba<=0, Ca<=3, Na<=1, Si<=0.2, Type<=0) [RHS<=0.7]` | #8605 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8293 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=1.2) [RHS<=0.7]` | #8623 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8295 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8363, #8517, #8616 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8308 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #8384, #8394, #8395 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8309 `K <- (Ba<=0, Fe<=0, ID<=2, Si<=1.2) [RHS<=0.7]` | #8389, #8393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8644 `K <- (Al<=0.2, Ca<=1, Si<=0.5, Type<=4) [RHS<=0.7]` | #8314, #8374, #8684 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8646 `K <- (Al<=0.3, Ca<=1, Si<=0.3, Type<=4) [RHS<=0.7]` | #8324, #8445, #8446 | sbilanciata × 3 |
| RHS=K, soglia 0.7 | #8743 `K <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=0.7]` | #8325 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8327 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #8330 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8328 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #8405 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8403 `K <- (Al<=0.6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8329 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8356 `K <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.4) [RHS<=0.7]` | #8335, #8354, #8415, #8663 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8694 `K <- (Ca<=1, ID<=6, Si<=0.9, Type<=0) [RHS<=0.7]` | #8336, #8353, #8355, #8665, #8718 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8337 `K <- (Al<=0.2, Ca<=1, ID<=10, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8514, #8614 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8729 `K <- (Al<=0.2, Ca<=1, ID<=12, Mg<=1.2) [RHS<=0.7]` | #8338, #8340, #8505 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8339 `K <- (Al<=0.1, Ca<=1, ID<=12, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8515, #8615 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8496 `K <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8344 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8757 `K <- (Ca<=1, ID<=2, Na<=0.9) [RHS<=0.7]` | #8350 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8464 `K <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8361, #8657 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8625 `K <- (Al<=0.2, Ba<=0, Ca<=2, ID<=12, Si<=0.5) [RHS<=0.7]` | #8364, #8365 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8609 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #8368, #8371, #8423, #8425, #8444, #8720 | condizione ridondante × 6 |
| RHS=K, soglia 0.7 | #8369 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=1.2, Si<=0.5) [RHS<=0.7]` | #8633, #8765 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8539 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8372, #8401, #8547, #8572, #8598, #8767, #8768 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8373 `K <- (Al<=0.1, Ba<=1, Ca<=1, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8545 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8375, #8554 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8535 `K <- (Al<=0.4, Ba<=0, Mg<=0.7, Si<=0.3) [RHS<=0.7]` | #8376, #8540, #8548, #8595, #8685 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8739 `K <- (Al<=0.1, Mg<=1.2, Na<=0.5, Si<=0.2) [RHS<=0.7]` | #8379, #8591 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8387 `K <- (Ca<=1, ID<=1, Si<=1.2) [RHS<=0.7]` | #8621, #8758 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #8388 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #8392, #8442 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8402 `K <- (Al<=0.8, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0.7]` | #8436 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8699 `K <- (Ca<=2, Mg<=0.6, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8409, #8411 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8430 `K <- (Al<=0.3, Ca<=3, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.7]` | #8674 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8434 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #8681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8447 `K <- (Al<=0.4, Ca<=1, Mg<=1.2, Si<=0.2) [RHS<=0.7]` | #8647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8450 `K <- (Al<=1.1, Ca<=1, Mg<=0.5, Si<=0.3) [RHS<=0.7]` | #8537, #8670, #8671, #8672 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8454 `K <- (Al<=0.8, ID<=6, Na<=0.5, Si<=0.1, Type<=0) [RHS<=0.7]` | #8471 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8462 `K <- (Ba<=0, ID<=7, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=0.7]` | #8457, #8585 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8463 `K <- (Ba<=0, ID<=5, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #8465, #8569 | sbilanciata × 2 |
| RHS=K, soglia 0.7 | #8466 `K <- (Ba<=0, ID<=5, Mg<=1.2, Na<=0.3, Si<=0.9) [RHS<=0.7]` | #8568 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8486 `K <- (Ba<=0, Mg<=0.5, Na<=1, Si<=0.2) [RHS<=0.7]` | #8482, #8525, #8542, #8586, #8588 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8485 `K <- (Ba<=0, Mg<=0.5, Na<=0.5, Si<=0.4) [RHS<=0.7]` | #8551, #8673, #8769 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #8500 `K <- (Ba<=0, ID<=4, Si<=0.7, Type<=0) [RHS<=0.7]` | #8752 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8509 `K <- (Ca<=0, Si<=0.1) [RHS<=0.7]` | #8726 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8725 `K <- (Ca<=1, Si<=0.1, Type<=4) [RHS<=0.7]` | #8511, #8648, #8687 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #8627 `K <- (Ca<=0, Na<=0.4, Type<=0) [RHS<=0.7]` | #8528, #8579, #8714, #8727 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #8686 `K <- (Al<=0.4, Ba<=0, Ca<=2, Si<=0.2) [RHS<=0.7]` | #8532, #8587, #8590, #8679 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #8534 `K <- (Al<=0.2, Ba<=0, Mg<=0.7, Si<=0.4) [RHS<=0.7]` | #8690 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8550 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=0.7]` | #8543, #8573, #8602 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #8584 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Type<=0) [RHS<=0.7]` | #8645 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8649 `K <- (Al<=0.8, Ca<=1, Si<=0.3, Type<=0) [RHS<=0.7]` | #8651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8692 `K <- (Al<=1.2, Ba<=2, Ca<=2, Si<=0) [RHS<=0.7]` | #8715 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8724 `K <- (Ba<=1, Ca<=2, Si<=0) [RHS<=0.7]` | #8764 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #8736 `K <- (Ba<=0, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=0.7]` | #8738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9104 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8770 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9275 `K <- (Ba<=0, Mg<=0.5, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8771, #9318, #9319, #9324, #9529 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8772 `K <- (Al<=0.5, ID<=2, Na<=0.4) [RHS<=0.6]` | #9237, #9705 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8775 `K <- (Al<=0.8, ID<=1, Na<=0.4) [RHS<=0.6]` | #8895, #9692 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8776 `K <- (Al<=0.8, ID<=2, Na<=0.2) [RHS<=0.6]` | #8872 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8777 `K <- (Al<=0.5, Na<=0.3, Si<=0) [RHS<=0.6]` | #8911, #8912, #8915, #8923, #8937, #8970, #8981, #9033, #9039, #9043, #9136, #9173, #9287, #9290, #9413, #9491, #9492, #9497, #9498, #9499, #9501, #9502, #9558, #9567, #9571, #9572, #9574, #9598, #9623, #9655, #9656, #9663, #9670, #9672 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=K, soglia 0.6 | #8778 `K <- (Al<=0, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9512 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8779 `K <- (Al<=0.6, Na<=0, Si<=0.5) [RHS<=0.6]` | #8782, #8920, #9037, #9128, #9297, #9351 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8780 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9045, #9108, #9429, #9665 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8781 `K <- (Al<=0.5, Na<=0.1, Si<=0.3) [RHS<=0.6]` | #9040, #9683 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8785 `K <- (Al<=0, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8991 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9094 `K <- (Ca<=2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8786, #9065, #9225, #9235, #9245, #9518 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8790 `K <- (Al<=0.5, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8787, #8803 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8791 `K <- (Al<=0.1, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9391 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9472 `K <- (Al<=0.1, Ba<=1, Ca<=1, ID<=12, Na<=0.3) [RHS<=0.6]` | #8792, #9470 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9255 `K <- (Al<=0.5, ID<=4, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #8793, #9056, #9088, #9364 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9055 `K <- (Al<=0.2, Ca<=1, ID<=12, Na<=0.3, Si<=1.2) [RHS<=0.6]` | #8794, #8900, #9057, #9471 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8795 `K <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8901, #9012, #9058 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9366 `K <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #8796, #8798, #9223, #9365 | sbilanciata × 4 |
| RHS=K, soglia 0.6 | #9369 `K <- (Ca<=2, ID<=12, Mg<=0.4, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8799, #9218 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9096 `K <- (Ca<=2, ID<=9, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8800, #8902, #9063, #9367 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9090 `K <- (Ca<=2, ID<=12, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8801, #8903, #9064, #9164 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9086 `K <- (Ca<=2, ID<=12, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #8802 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9410 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Type<=0) [RHS<=0.6]` | #8804, #8928, #8931, #9544, #9546 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8805 `K <- (Al<=1, Ca<=1, Mg<=0.1, Na<=1.2, Type<=0) [RHS<=0.6]` | #8927, #8933, #8973, #9545 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9288 `K <- (Ca<=0, Mg<=0.2, Si<=1.2) [RHS<=0.6]` | #8806, #8909, #8936, #8974, #9402, #9408, #9409, #9412, #9452, #9587 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9451 `K <- (Al<=0, Ca<=1, Mg<=0.4) [RHS<=0.6]` | #8807, #8837, #8874, #9165, #9493 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8808 `K <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #8838 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8809 `K <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #8877, #8881 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9292 `K <- (Al<=0, Mg<=0.4, Na<=0.5) [RHS<=0.6]` | #8810, #9100 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8811 `K <- (Al<=1.2, Ba<=0, Mg<=1.2, Na<=0) [RHS<=0.6]` | #8882, #8887, #9099, #9269, #9511, #9535, #9536 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9272 `K <- (Ba<=0, Mg<=0.2, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #8812, #9313 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9273 `K <- (Ba<=0, Mg<=0.2, Na<=0.1, Si<=1.2) [RHS<=0.6]` | #8813, #8886 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8820 `K <- (Ba<=0, ID<=2, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8814, #8824, #8938, #9390, #9457, #9559 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8815 `K <- (Ba<=0, ID<=6, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8835, #9214 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8817 `K <- (Ba<=0, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #8871, #9213, #9232, #9233, #9519, #9522, #9621, #9688, #9689 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=K, soglia 0.6 | #8819 `K <- (Ba<=0, ID<=1, Mg<=0.4, Si<=1.2) [RHS<=0.6]` | #8898, #8940, #8994, #9007, #9456 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8951 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #8823, #9115, #9447, #9585 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9204 `K <- (Ba<=0, ID<=12, Mg<=0.2, Na<=0.9, Si<=0.8) [RHS<=0.6]` | #8825, #8827, #8860, #9206, #9401 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8826 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9203 `K <- (Ba<=0, ID<=8, Mg<=0.2, Na<=1.1, Si<=0.8) [RHS<=0.6]` | #8828, #8857, #8859, #9371, #9372, #9374, #9383, #9398, #9400, #9560 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8829 `K <- (Al<=0.8, Ba<=0, ID<=12, Mg<=0.1, Si<=1.2) [RHS<=0.6]` | #8858, #9205 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8830 `K <- (Al<=0.8, Ba<=0, ID<=6, Mg<=0.3, Si<=1.2) [RHS<=0.6]` | #8831, #8832, #8834, #9202, #9212, #9378, #9379, #9380, #9562 | sbilanciata × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8995 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #8833, #8836, #8998, #9209, #9210, #9296, #9370, #9373, #9381, #9384, #9465, #9466, #9467, #9514, #9520 | condizione ridondante × 14; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8839 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #9120 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8840 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #9125 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8842 `K <- (Ca<=1, Fe<=0, ID<=5, Si<=0.3) [RHS<=0.6]` | #8883, #9048, #9049, #9707 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9392 `K <- (Ca<=0, ID<=1) [RHS<=0.6]` | #8843, #8844, #8848, #8851, #8852, #8855, #9031, #9077, #9083, #9151, #9236, #9238, #9242, #9294, #9341, #9363, #9403, #9461, #9463, #9464, #9476, #9480, #9541, #9565, #9575, #9576, #9584, #9603, #9604, #9606, #9611, #9613, #9701, #9702, #9704 | condizione ridondante × 35 |
| RHS=K, soglia 0.6 | #9477 `K <- (Al<=0.5, Ca<=1, ID<=1) [RHS<=0.6]` | #8845, #9577, #9605 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8847 `K <- (Ca<=1, ID<=4, Mg<=0.3, Na<=1.2) [RHS<=0.6]` | #8846, #8849, #9084, #9161, #9566, #9578 | sbilanciata × 3; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8850 `K <- (Ca<=1, ID<=3, Mg<=1.2, Na<=0.8) [RHS<=0.6]` | #9080, #9228, #9614 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #8853 `K <- (Ca<=1, ID<=6, Mg<=1.2, Na<=0.1) [RHS<=0.6]` | #8854, #9085, #9089 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9091 `K <- (Ca<=2, ID<=3, Na<=0.4, Si<=1.2) [RHS<=0.6]` | #8856, #8987, #9250 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9082 `K <- (Ca<=1, ID<=12, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #8862, #9517 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8863 `K <- (Al<=0, Ba<=0, Si<=0.1, Type<=3) [RHS<=0.6]` | #9191, #9192, #9337 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9405 `K <- (Ba<=0, Mg<=0.5, Si<=0) [RHS<=0.6]` | #8864, #8865, #8960, #8961, #8964, #8980, #9186, #9195, #9276, #9280, #9339, #9417, #9419, #9421, #9443, #9488, #9489, #9490, #9496, #9573, #9617, #9619, #9662, #9671, #9676, #9677, #9682 | condizione ridondante × 27 |
| RHS=K, soglia 0.6 | #9435 `K <- (Al<=1.1, Ba<=0, Mg<=0.4, Si<=0.4, Type<=0) [RHS<=0.6]` | #8866, #8932, #8958, #9556 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9032 `K <- (Al<=0, Ca<=1, Na<=0.5, Si<=1.2) [RHS<=0.6]` | #8873, #9407, #9494, #9543, #9588, #9589, #9668 | sbilanciata × 6; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9034 `K <- (Al<=0.1, Ca<=2, Na<=0.3, Si<=0.6) [RHS<=0.6]` | #8876, #9069 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9029 `K <- (Al<=0, Ca<=1, Na<=0.7, Si<=0.2) [RHS<=0.6]` | #8878, #9139, #9300, #9427, #9526, #9631 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #8879 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.2, Type<=3) [RHS<=0.6]` | #9102 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9513 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.2) [RHS<=0.6]` | #8880, #9103 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8884 `K <- (Ba<=0, Ca<=2, Na<=0, Type<=0) [RHS<=0.6]` | #8953, #8979, #9181, #9187, #9298, #9334, #9504, #9669 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #9395 `K <- (Ca<=1, Mg<=1.2, Na<=0) [RHS<=0.6]` | #8885, #9035, #9657 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9137 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #8888, #9003 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8889 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #8890, #8891, #8939, #9004, #9200, #9207, #9208, #9222, #9385, #9389, #9454, #9455, #9458, #9474, #9563, #9687 | condizione ridondante × 11; sbilanciata × 5 |
| RHS=K, soglia 0.6 | #8893 `K <- (Al<=1.1, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.6]` | #9006, #9386, #9388, #9690 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #8894 `K <- (Al<=0.2, Ba<=0, ID<=12, Na<=0.1) [RHS<=0.6]` | #9251 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8896 `K <- (Al<=0.1, Ba<=1, ID<=4, Na<=0.4) [RHS<=0.6]` | #8990, #9020, #9059, #9243, #9257 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8897 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.3) [RHS<=0.6]` | #9211, #9382, #9459, #9468, #9515 | condizione ridondante × 5 |
| RHS=K, soglia 0.6 | #8899 `K <- (Al<=1.2, Ba<=0, ID<=3, Na<=0.1) [RHS<=0.6]` | #9008 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8905 `K <- (Al<=0, Na<=0.1, Type<=3) [RHS<=0.6]` | #9345, #9352 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8908 `K <- (Al<=0.5, Si<=0, Type<=1) [RHS<=0.6]` | #9597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9289 `K <- (Ca<=0, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #8910, #9295, #9486, #9564, #9591 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8913 `K <- (Ca<=1, Mg<=0.4, Na<=0.5, Si<=0.4) [RHS<=0.6]` | #9266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8917 `K <- (Ca<=1, Mg<=0, Na<=1.1, Si<=0.5) [RHS<=0.6]` | #8914, #8935, #9547, #9548, #9638, #9639 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9291 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #8918 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9038 `K <- (Al<=0.7, Ca<=2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #8919, #9131, #9177, #9503 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #8921 `K <- (Ca<=2, Mg<=0.2, Na<=0.1, Si<=0.5) [RHS<=0.6]` | #9281, #9664 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8922 `K <- (Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #8966, #9147, #9555 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #8924 `K <- (Ca<=2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9325, #9643 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8926 `K <- (Al<=0.8, Ca<=1, Mg<=0.4, Si<=0.4, Type<=3) [RHS<=0.6]` | #9299, #9444, #9630 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9017 `K <- (Al<=0.8, Ba<=0, Ca<=1, Mg<=0.1, Si<=1) [RHS<=0.6]` | #8929, #9633 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #8930 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Si<=0.9, Type<=1) [RHS<=0.6]` | #8934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8949 `K <- (Ba<=0, ID<=1, Si<=0.3) [RHS<=0.6]` | #9095, #9433, #9699 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9274 `K <- (Ba<=0, Mg<=0.7, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #8952, #8982, #9317, #9323 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #8957 `K <- (Ba<=0, Mg<=0.2, Na<=1.1, Si<=0.7, Type<=0) [RHS<=0.6]` | #8955, #9434, #9523 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9118 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.1, Type<=0) [RHS<=0.6]` | #8956, #9117, #9438, #9482, #9483, #9484, #9524 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9616 `K <- (Ba<=0, Mg<=0.4, Si<=0.1, Type<=0) [RHS<=0.6]` | #8959 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9179 `K <- (Ba<=0, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #8962, #9150, #9265, #9534, #9551 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8963 `K <- (Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4, Type<=0) [RHS<=0.6]` | #8983 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9645 `K <- (Al<=0.8, Ca<=3, Mg<=0.2, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #8965, #9335, #9652 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9268 `K <- (Ba<=0, Mg<=0, Na<=0.6, Si<=0.8) [RHS<=0.6]` | #8967, #9311, #9312, #9314, #9348, #9350 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9500 `K <- (Ca<=2, Na<=0.3, Si<=0.3, Type<=0) [RHS<=0.6]` | #8968, #9072, #9552 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9659 `K <- (Ca<=2, Na<=0, Si<=0.4) [RHS<=0.6]` | #8969, #9189 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9550 `K <- (Ca<=2, Mg<=0.5, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #8971, #9142, #9145, #9557 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #8976 `K <- (Al<=0.4, Mg<=0.2, Si<=0) [RHS<=0.6]` | #8977, #9184, #9267, #9277, #9282, #9406, #9418, #9420, #9426, #9448, #9569, #9618 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9180 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=2) [RHS<=0.6]` | #8978, #9415, #9422 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9134 `K <- (Al<=0.7, Na<=0.3, Si<=0.2, Type<=0) [RHS<=0.6]` | #8984, #9183, #9424 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8988 `K <- (Al<=0.8, ID<=3, Mg<=1.2, Na<=0.2) [RHS<=0.6]` | #9695 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #8989 `K <- (Al<=0.8, ID<=3, Mg<=0, Na<=0.4) [RHS<=0.6]` | #9220 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9153 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #8992, #9010, #9162, #9286, #9357, #9399 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9479 `K <- (Al<=0, Ca<=1, ID<=5) [RHS<=0.6]` | #8996, #9227, #9240, #9241, #9293, #9462, #9602, #9610 | condizione ridondante × 8 |
| RHS=K, soglia 0.6 | #8997 `K <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4) [RHS<=0.6]` | #9609 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9138 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #9000, #9600 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9001 `K <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.2) [RHS<=0.6]` | #9612 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9629 `K <- (Al<=1, Ca<=1, ID<=8, Mg<=0.2, Na<=1.2) [RHS<=0.6]` | #9009, #9011, #9152, #9285, #9355 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9014 `K <- (Al<=1.1, Ba<=0, Fe<=0, ID<=4, Na<=0.6) [RHS<=0.6]` | #9110, #9508 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9015 `K <- (Al<=1.2, Ba<=0, Fe<=0, ID<=2, Na<=0.8) [RHS<=0.6]` | #9201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9634 `K <- (Al<=0.5, Ca<=1, Mg<=0.2, Na<=1.2, Si<=0.8) [RHS<=0.6]` | #9016, #9018, #9632, #9635, #9636 | sbilanciata × 5 |
| RHS=K, soglia 0.6 | #9349 `K <- (Ba<=0, Ca<=8, Mg<=0, Na<=1.1, Si<=0.4) [RHS<=0.6]` | #9019, #9347 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9023 `K <- (Al<=0.5, Ba<=0, Ca<=2, Fe<=0, ID<=5) [RHS<=0.6]` | #9109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9590 `K <- (Al<=0.2, Ca<=1, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9036, #9101, #9168 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9042 `K <- (Al<=0.1, Ca<=3, Na<=0.1, Si<=0.6) [RHS<=0.6]` | #9132, #9675 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9044 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #9540 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9047 `K <- (Al<=0, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.6]` | #9344 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9579 `K <- (Ca<=1, ID<=5, Mg<=0.4, Si<=0.9) [RHS<=0.6]` | #9050, #9075, #9159, #9359, #9625 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9078 `K <- (Ca<=1, ID<=6, Na<=0.2, Si<=0.9) [RHS<=0.6]` | #9051, #9054, #9361, #9626 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9079 `K <- (Ca<=1, ID<=6, Na<=0.3, Si<=0.5) [RHS<=0.6]` | #9052, #9362 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9060 `K <- (Al<=0.8, Ca<=3, ID<=8, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9253 `K <- (Al<=0.5, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9061, #9247 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9062 `K <- (Al<=0.8, Ca<=3, ID<=12, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9248 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9126 `K <- (Al<=0.8, Na<=0.3, Si<=0.1, Type<=0) [RHS<=0.6]` | #9066 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9068 `K <- (Al<=0.1, Mg<=0.4, Na<=0.4, Si<=0.6, Type<=4) [RHS<=0.6]` | #9640 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9073 `K <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9581 `K <- (Ca<=1, ID<=5, Mg<=0.5, Si<=0.3) [RHS<=0.6]` | #9076, #9542 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9092 `K <- (Ca<=2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=0.6]` | #9258, #9698 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9093 `K <- (Ca<=2, ID<=5, Na<=0.4, Si<=0.2) [RHS<=0.6]` | #9259, #9685 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9215 `K <- (Ba<=0, ID<=6, Mg<=0.3, Na<=0.3, Si<=0.9) [RHS<=0.6]` | #9097, #9376, #9469 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9321 `K <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9105, #9320 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9106 `K <- (Al<=0.4, Ba<=0, Ca<=2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9322 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9510 `K <- (Al<=0.2, Ba<=0, Ca<=2, Na<=0.1) [RHS<=0.6]` | #9107, #9416 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9122 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Na<=0.9, Type<=0) [RHS<=0.6]` | #9119, #9437, #9481, #9485, #9525, #9527 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9593 `K <- (Al<=0.2, Ca<=1, Mg<=0.4, Na<=1.2) [RHS<=0.6]` | #9124, #9310, #9393, #9411, #9442 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9130 `K <- (Al<=0.7, Na<=0.1, Si<=0.4, Type<=0) [RHS<=0.6]` | #9185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9171 `K <- (Al<=0.4, Ca<=2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=0.6]` | #9140, #9146, #9170, #9172, #9528 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9505 `K <- (Ca<=2, Na<=0.2, Si<=0.3, Type<=3) [RHS<=0.6]` | #9141, #9143, #9169, #9178, #9530, #9553 | condizione ridondante × 6 |
| RHS=K, soglia 0.6 | #9651 `K <- (Al<=0.4, Ca<=2, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9144, #9148, #9531, #9532 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #9149 `K <- (Al<=0.3, Ca<=3, Mg<=0.4, Na<=0.5, Si<=0.1, Type<=4) [RHS<=0.6]` | #9533 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9155 `K <- (Al<=1.1, Ca<=1, ID<=12, Mg<=0.2, Si<=0.7) [RHS<=0.6]` | #9154, #9356, #9358 | sbilanciata × 3 |
| RHS=K, soglia 0.6 | #9582 `K <- (Ca<=1, ID<=6, Mg<=0.3, Si<=0.9) [RHS<=0.6]` | #9156, #9157, #9158, #9160, #9561, #9580, #9608, #9627, #9628 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9175 `K <- (Al<=0.7, Ca<=3, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.6]` | #9430 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9506 `K <- (Ca<=2, Na<=0.3, Si<=0.1, Type<=3) [RHS<=0.6]` | #9176, #9554 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9193 `K <- (Al<=0.8, Ca<=1, Mg<=0.2, Si<=0.4) [RHS<=0.6]` | #9340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9194 `K <- (Al<=0.3, Ca<=1, Mg<=0.4, Si<=0.4) [RHS<=0.6]` | #9336 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9196 `K <- (Al<=0.9, Ca<=1, Mg<=0, Si<=0.4) [RHS<=0.6]` | #9197, #9450 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9198 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #9637 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9199 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Si<=1) [RHS<=0.6]` | #9309, #9440, #9592 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #9216 `K <- (Ba<=1, ID<=12, Mg<=0.2, Na<=0.2, Si<=0.4) [RHS<=0.6]` | #9368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9217 `K <- (Ba<=1, ID<=12, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=0.6]` | #9219, #9221 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9686 `K <- (Ba<=0, ID<=12, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9224 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9244 `K <- (Al<=0, Ca<=2, ID<=12, Na<=0.5) [RHS<=0.6]` | #9264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9700 `K <- (Ba<=1, ID<=7, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9252, #9263 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9254 `K <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.5) [RHS<=0.6]` | #9693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9256 `K <- (Al<=0.8, ID<=4, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9261, #9694, #9697 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #9270 `K <- (Ba<=0, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=0.6]` | #9307, #9316, #9394 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9278 `K <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0.6]` | #9327, #9332, #9641 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #9279 `K <- (Ba<=1, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0.6]` | #9328, #9646 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9283 `K <- (Ba<=1, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9331, #9642 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9284 `K <- (Ba<=1, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=0.6]` | #9678, #9681 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #9306 `K <- (Al<=0.7, Ba<=0, Mg<=0.2, Na<=0.8, Si<=1.1) [RHS<=0.6]` | #9301, #9305 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9302 `K <- (Al<=0.8, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=0.6]` | #9439 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9303 `K <- (Al<=0.5, Ba<=0, Mg<=0.2, Na<=1.2, Si<=0.9) [RHS<=0.6]` | #9304, #9441 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #9326 `K <- (Al<=0.5, Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=0.6]` | #9330, #9644, #9648 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9329 `K <- (Al<=0.5, Ba<=2, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0.6]` | #9647 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9666 `K <- (Al<=0.7, Mg<=0.3, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9333, #9650 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9338 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.1) [RHS<=0.6]` | #9436 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9375 `K <- (Al<=1, Ba<=0, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=0.6]` | #9377 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9396 `K <- (Ca<=0, Mg<=1.2, Na<=0.3) [RHS<=0.6]` | #9654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #9539 `K <- (Al<=0.4, Ba<=0, Na<=0.3, Si<=0.2) [RHS<=0.6]` | #9423 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9449 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #9538 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #9478 `K <- (Al<=0.2, Ca<=1, ID<=4) [RHS<=0.6]` | #9601, #9607 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #9679 `K <- (Al<=0.2, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=0.6]` | #9649 | condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9708 `K <- (Al<=0.6, ID<=2, Na<=0.1) [RHS<=0.5]` | #9757, #9969 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9709 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #9769, #9943 | condizione ridondante × 2 |
| RHS=K, soglia 0.5 | #9710 `K <- (Al<=0.1, ID<=3, Na<=0.3) [RHS<=0.5]` | #9770, #9803, #9820, #9944, #9963 | condizione ridondante × 5 |
| RHS=K, soglia 0.5 | #9711 `K <- (Al<=0.1, ID<=1, Na<=0.4) [RHS<=0.5]` | #9818 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9773 `K <- (Al<=0, Ba<=0, ID<=4, Na<=1.1) [RHS<=0.5]` | #9713, #9714, #9715, #9749, #9750, #9784, #9785, #9787, #9788, #9816, #9817, #9823, #9824, #9825, #9837, #9839, #9906, #9907, #9949, #9950, #9973, #9974, #9975 | condizione ridondante × 16; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=K, soglia 0.5 | #9716 `K <- (Al<=0, Ba<=0, ID<=8, Mg<=0.1, Si<=0.9) [RHS<=0.5]` | #9747, #9884, #9908 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9717 `K <- (Al<=0.1, ID<=8, Mg<=1.2, Na<=0.2, Si<=0.6) [RHS<=0.5]` | #9718, #9815, #9838, #9842, #9909 | a parità di distanza, si tiene la prima nell'ordine del file × 4; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9960 `K <- (Al<=0.8, ID<=6, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9719, #9721, #9738, #9754, #9755, #9834, #9856, #9905, #9912 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=K, soglia 0.5 | #9850 `K <- (Ca<=2, ID<=12, Na<=0.1, Si<=0.3) [RHS<=0.5]` | #9722, #9844, #9925, #9936, #9955 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9723 `K <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9845 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9800 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0) [RHS<=0.5]` | #9724, #9782, #9786, #9864 | condizione ridondante × 4 |
| RHS=K, soglia 0.5 | #9730 `K <- (Al<=0.5, Na<=0.1, Si<=0) [RHS<=0.5]` | #9790, #9794, #9827, #9895, #9923 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9848 `K <- (Ca<=2, ID<=3, Na<=0.1, Si<=1.1) [RHS<=0.5]` | #9733, #9751, #9758, #9768, #9801, #9808, #9811, #9832, #9849, #9927, #9953, #9954 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=K, soglia 0.5 | #9734 `K <- (Ca<=1, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9777, #9879 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9744 `K <- (Al<=1.1, Ba<=0, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.5]` | #9807, #9899 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9772 `K <- (Al<=0.4, Ba<=0, ID<=6, Na<=0.1) [RHS<=0.5]` | #9745, #9900, #9902, #9930 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9748 `K <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0, Na<=0.1) [RHS<=0.5]` | #9809, #9901 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9778 `K <- (Ca<=2, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #9917, #9941 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9780 `K <- (Ca<=2, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9920, #9938 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.5 | #9804 `K <- (Al<=0, ID<=8, Mg<=1.2, Na<=0.5) [RHS<=0.5]` | #9836, #9951, #9958 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.5 | #9819 `K <- (Al<=0.9, Ca<=0, ID<=1) [RHS<=0.5]` | #9822, #9829, #9841, #9853, #9861, #9971, #9972 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.5 | #9962 `K <- (Al<=0.2, ID<=8, Na<=0.1, Si<=0.5) [RHS<=0.5]` | #9840, #9913, #9964 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.5 | #9858 `K <- (Ca<=2, ID<=8, Na<=0.1, Si<=0.4) [RHS<=0.5]` | #9843, #9924, #9935, #9959 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #9916 `K <- (Al<=0.1, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=0.5]` | #9886 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #9977 `K <- (Al<=0, ID<=4, Na<=0.5) [RHS<=0.4]` | #10052, #10071, #10091, #10159 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #9981 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.3, Type<=0) [RHS<=0.4]` | #9986, #10035, #10088, #10106, #10118 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10059 `K <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0.4]` | #9990, #10085, #10103, #10108 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #9993 `K <- (Al<=0, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #10075, #10111 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #10004 `K <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0, Na<=0.3) [RHS<=0.4]` | #10066, #10102, #10107, #10120 | condizione ridondante × 4 |
| RHS=K, soglia 0.4 | #10022 `K <- (Al<=0, Ba<=0, ID<=4, Na<=0.7, Si<=0.2) [RHS<=0.4]` | #10092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10023 `K <- (Al<=0.1, Ba<=0, ID<=1, Na<=0.7, Si<=0.7) [RHS<=0.4]` | #10164 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10171 `K <- (Al<=0.1, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0.4]` | #10034 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10063 `K <- (Al<=0.1, Ca<=0, ID<=1, Type<=0) [RHS<=0.4]` | #10160, #10161 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.4 | #10069 `K <- (Al<=0.1, ID<=1, Si<=0.2, Type<=0) [RHS<=0.4]` | #10168 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.4 | #10149 `K <- (Al<=0.1, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.4]` | #10080 | condizione ridondante × 1 |
| RHS=K, soglia 0.4 | #10167 `K <- (Al<=0.1, ID<=1, Na<=0.4, Si<=0.7) [RHS<=0.4]` | #10094, #10100 | condizione ridondante × 2 |
| RHS=K, soglia 0.4 | #10116 `K <- (Al<=0.1, Ca<=1, Mg<=0, Na<=0.2) [RHS<=0.4]` | #10142 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10180 `K <- (Al<=0.6, ID<=1, Na<=0.1) [RHS<=0.3]` | #10201, #10215, #10241 | condizione ridondante × 3 |
| RHS=K, soglia 0.3 | #10185 `K <- (Al<=0.1, ID<=11, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #10186, #10223 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10187 `K <- (Al<=0.1, ID<=12, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0.3]` | #10204, #10221, #10278 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10189 `K <- (Al<=0.6, ID<=10, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.3]` | #10190, #10209, #10299 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.3 | #10192 `K <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10222 | condizione ridondante × 1 |
| RHS=K, soglia 0.3 | #10275 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10193, #10210, #10300, #10306, #10319 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10240 `K <- (Al<=0, ID<=4, Mg<=1.2, Na<=0.5) [RHS<=0.3]` | #10194, #10220, #10224, #10248, #10249, #10253, #10264, #10315, #10320, #10321 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #10211 `K <- (Ca<=2, ID<=9, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0.3]` | #10298 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10227 `K <- (Al<=0, Ba<=0, Na<=0.2, Si<=0.1, Type<=2) [RHS<=0.3]` | #10276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10233 `K <- (Al<=0, Ba<=0, ID<=4, Si<=0.2) [RHS<=0.3]` | #10277, #10305, #10324 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.3 | #10251 `K <- (Ca<=2, ID<=9, Na<=0.1, Si<=0.2, Type<=0) [RHS<=0.3]` | #10310, #10311, #10318 | sbilanciata × 3 |
| RHS=K, soglia 0.2 | #10510 `K <- (Al<=0.1, Mg<=0, Na<=0.1, Si<=0.6) [RHS<=0.2]` | #10333, #10338, #10339, #10379, #10532, #10534 | condizione ridondante × 6 |
| RHS=K, soglia 0.2 | #10359 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10336, #10344, #10346, #10381, #10383, #10516 | condizione ridondante × 6 |
| RHS=K, soglia 0.2 | #10470 `K <- (Ca<=2, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.2]` | #10340, #10384, #10518, #10525, #10537, #10550 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.2 | #10431 `K <- (Al<=0, ID<=6, Mg<=0.8, Na<=0.4) [RHS<=0.2]` | #10347, #10348, #10352, #10432, #10458, #10460, #10461, #10546, #10556 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #10361 `K <- (Ca<=2, ID<=3, Mg<=0, Na<=0.1) [RHS<=0.2]` | #10394, #10434 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 11 | #10751 `Ca <- (Ba<=12) [RHS<=11]` | #10748, #10749, #10750, #10752 | sbilanciata × 4 |
| RHS=Ca, soglia 10 | #10758 `Ca <- (Type<=4) [RHS<=10]` | #10754, #10757 | sbilanciata × 2 |
| RHS=Ca, soglia 10 | #10755 `Ca <- (Si<=1.2) [RHS<=10]` | #10756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 9 | #10759 `Ca <- (Type<=2) [RHS<=9]` | #10763, #10767, #10770 | condizione ridondante × 3 |
| RHS=Ca, soglia 9 | #10760 `Ca <- (Al<=0.6) [RHS<=9]` | #10769 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10761 `Ca <- (Ba<=0, Si<=1.2) [RHS<=9]` | #10764 | condizione ridondante × 1 |
| RHS=Ca, soglia 9 | #10766 `Ca <- (Mg<=1.2, Si<=1.2) [RHS<=9]` | #10768 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10773 `Ca <- (Al<=0.6, K<=0) [RHS<=8]` | #10779 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 8 | #10788 `Ca <- (Al<=1, Na<=1.2) [RHS<=8]` | #10774, #10785, #10787 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 8 | #10783 `Ca <- (Al<=0.9, Si<=1.2) [RHS<=8]` | #10776 | condizione ridondante × 1 |
| RHS=Ca, soglia 8 | #10781 `Ca <- (Na<=1.2, Type<=2) [RHS<=8]` | #10780, #10782, #10791, #10792 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10840 `Ca <- (ID<=12, K<=0.5, Na<=0.7) [RHS<=7]` | #10793, #10837 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10830 `Ca <- (Al<=0.9, Mg<=1.2, Si<=1.2) [RHS<=7]` | #10795, #10796, #10800, #10824, #10842, #10843, #10844, #10852, #10863 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 7 | #10836 `Ca <- (Al<=0.2, Mg<=1.2) [RHS<=7]` | #10797 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10798 `Ca <- (Mg<=1.2, Na<=0.6) [RHS<=7]` | #10828, #10829, #10864 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 7 | #10799 `Ca <- (Ba<=0, Na<=0) [RHS<=7]` | #10825, #10833 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 7 | #10819 `Ca <- (Al<=1.2, Si<=1.1, Type<=4) [RHS<=7]` | #10801, #10820, #10822 | sbilanciata × 3 |
| RHS=Ca, soglia 7 | #10802 `Ca <- (Ba<=1, K<=1.2, Si<=0.5) [RHS<=7]` | #10807 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10808 `Ca <- (Al<=1.2, Ba<=0, Si<=1.1) [RHS<=7]` | #10803, #10806 | sbilanciata × 2 |
| RHS=Ca, soglia 7 | #10832 `Ca <- (Si<=0.7, Type<=2) [RHS<=7]` | #10804, #10823, #10845 | condizione ridondante × 3 |
| RHS=Ca, soglia 7 | #10856 `Ca <- (Al<=0.2, ID<=12, K<=0.4) [RHS<=7]` | #10809 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10811 `Ca <- (ID<=6, Na<=1.1) [RHS<=7]` | #10839 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10812 `Ca <- (ID<=8, Na<=0.7) [RHS<=7]` | #10838 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10814 `Ca <- (Al<=0.4, Na<=0.4, Type<=0) [RHS<=7]` | #10817 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10858 `Ca <- (Al<=0.2, K<=0.3, Type<=0) [RHS<=7]` | #10818 | condizione ridondante × 1 |
| RHS=Ca, soglia 7 | #10826 `Ca <- (K<=0.3, Na<=0.5) [RHS<=7]` | #10827 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10831 `Ca <- (Si<=0.2, Type<=4) [RHS<=7]` | #10850 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10848 `Ca <- (Al<=0.4, K<=0.3, Na<=1.2) [RHS<=7]` | #10849 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 7 | #10855 `Ca <- (Al<=0.8, Si<=0.2) [RHS<=7]` | #10861 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10866 `Ca <- (Al<=0.1, Na<=1.2, Si<=1.2) [RHS<=6]` | #10905, #10958 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10932 `Ca <- (Al<=0.9, Mg<=1.2, Si<=0.6) [RHS<=6]` | #10867, #10956, #10965, #11004 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10868 `Ca <- (Mg<=1.2, Na<=0.3) [RHS<=6]` | #10922, #10975, #11006 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10869 `Ca <- (Al<=1.1, K<=0, Si<=1.1) [RHS<=6]` | #10910, #10962, #10967 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10990 `Ca <- (Al<=0.2, Si<=0.5) [RHS<=6]` | #10870 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10871 `Ca <- (Al<=0.6, K<=0.5, Si<=0) [RHS<=6]` | #10876, #10895 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10872 `Ca <- (Al<=0.2, K<=0.5, Si<=1.1) [RHS<=6]` | #10896, #10906, #10942, #10968, #10991 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10913 `Ca <- (K<=0.1, Na<=0.7) [RHS<=6]` | #10873, #10959 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10875 `Ca <- (Al<=0.6, K<=0.4, Si<=0.1) [RHS<=6]` | #10874, #10880, #10931 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10877 `Ca <- (Al<=0.4, K<=0.4, Si<=0.2) [RHS<=6]` | #10878 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #11003 `Ca <- (ID<=12, Na<=1, Si<=0.5) [RHS<=6]` | #10881, #11001 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #11002 `Ca <- (ID<=11, Na<=1, Si<=1.2) [RHS<=6]` | #10882, #10900, #10923, #10940, #10984, #11000 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10939 `Ca <- (Mg<=1.2, Type<=2) [RHS<=6]` | #10883, #10884, #10916, #10934, #10935, #10938, #10941, #10943, #10950, #10964, #10966, #10981, #10986 | condizione ridondante × 13 |
| RHS=Ca, soglia 6 | #10914 `Ca <- (K<=0.5, Na<=0) [RHS<=6]` | #10885, #10903, #10960 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #10973 `Ca <- (K<=0.5, Na<=1.2, Si<=0.9) [RHS<=6]` | #10886, #10887, #10888, #10889, #10890, #10892, #10936, #10972, #10977 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10920 `Ca <- (Ba<=0, Na<=0.6, Si<=1) [RHS<=6]` | #10891, #10946 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10982 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=1.2) [RHS<=6]` | #10897 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10992 `Ca <- (Al<=0.7, K<=0.3, Si<=1.2, Type<=0) [RHS<=6]` | #10898, #10994 | sbilanciata × 2 |
| RHS=Ca, soglia 6 | #10899 `Ca <- (ID<=4, Na<=1.2) [RHS<=6]` | #10909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10921 `Ca <- (Ba<=1, Na<=1, Si<=0.2) [RHS<=6]` | #10901, #10933, #11008 | sbilanciata × 3 |
| RHS=Ca, soglia 6 | #10904 `Ca <- (Al<=0.1, Na<=0.5, Type<=0) [RHS<=6]` | #10902 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10911 `Ca <- (K<=0, Si<=1.2, Type<=0) [RHS<=6]` | #10995 | condizione ridondante × 1 |
| RHS=Ca, soglia 6 | #10915 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.6) [RHS<=6]` | #10963, #10976 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 6 | #10918 `Ca <- (Na<=0.5, Si<=0.5) [RHS<=6]` | #10919, #11009 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10925 `Ca <- (Al<=0.8, ID<=10, Si<=0.4) [RHS<=6]` | #10928 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 6 | #10945 `Ca <- (Al<=1, Ba<=0, Na<=1.2, Si<=0.8) [RHS<=6]` | #10944, #10947, #10948, #10979, #10980 | sbilanciata × 5 |
| RHS=Ca, soglia 6 | #11005 `Ca <- (Na<=1, Si<=0.8, Type<=1) [RHS<=6]` | #10951, #10954, #10955 | condizione ridondante × 3 |
| RHS=Ca, soglia 6 | #11007 `Ca <- (Na<=0.6, Si<=1, Type<=1) [RHS<=6]` | #10952, #10953 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10974 `Ca <- (K<=0.2, Na<=1.2, Si<=1.2) [RHS<=6]` | #10969, #10998 | condizione ridondante × 2 |
| RHS=Ca, soglia 6 | #10970 `Ca <- (Al<=0.4, Ba<=1, K<=0.4, Si<=1.1) [RHS<=6]` | #10971, #10987, #10996, #10997 | sbilanciata × 4 |
| RHS=Ca, soglia 6 | #10983 `Ca <- (Al<=0.1, ID<=10) [RHS<=6]` | #10989 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11098 `Ca <- (Al<=0, Na<=1.2, Type<=0) [RHS<=5]` | #11010, #11102, #11251 | sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11087 `Ca <- (ID<=4, Na<=0.3) [RHS<=5]` | #11011, #11155 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11258 `Ca <- (Al<=0.3, ID<=4) [RHS<=5]` | #11012, #11260 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11013 `Ca <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=5]` | #11158, #11283 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11257 `Ca <- (Al<=0.1, ID<=8) [RHS<=5]` | #11014 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11015 `Ca <- (Al<=0.5, ID<=9, Na<=0.2) [RHS<=5]` | #11160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11016 `Ca <- (Al<=0.1, ID<=12, Na<=0.6) [RHS<=5]` | #11086, #11261 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11017 `Ca <- (Al<=0.5, ID<=12, Na<=0) [RHS<=5]` | #11156 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11166 `Ca <- (Mg<=1.2, Na<=0.3, Type<=2) [RHS<=5]` | #11018, #11031, #11170 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11029 `Ca <- (Al<=0.7, Na<=0.9, Si<=0.1) [RHS<=5]` | #11021, #11056, #11195, #11227, #11228, #11289 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11022 `Ca <- (Al<=0.7, Na<=1.2, Si<=0) [RHS<=5]` | #11026, #11135 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 5 | #11115 `Ca <- (Na<=0.3, Si<=0.4) [RHS<=5]` | #11024 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11242 `Ca <- (Al<=0.3, Na<=0) [RHS<=5]` | #11025, #11078, #11097, #11203 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11149 `Ca <- (Al<=0, Mg<=1.2) [RHS<=5]` | #11027 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11116 `Ca <- (Na<=0.5, Si<=0.1) [RHS<=5]` | #11028, #11130, #11133, #11184 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11177 `Ca <- (Al<=0.1, Mg<=1.2, Type<=4) [RHS<=5]` | #11032, #11239 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11114 `Ca <- (K<=0.7, Mg<=1.2, Na<=1.2) [RHS<=5]` | #11033, #11034, #11036, #11045, #11051, #11052, #11053, #11094, #11095, #11144, #11145, #11146, #11147, #11150, #11152, #11171, #11175, #11178, #11202, #11219, #11220, #11222, #11223, #11240, #11263, #11266, #11267, #11285, #11286, #11287 | condizione ridondante × 28; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11153 `Ca <- (Al<=0.2, K<=0.5, Mg<=1.2) [RHS<=5]` | #11035, #11096, #11288 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11038 `Ca <- (Mg<=1.2, Na<=0) [RHS<=5]` | #11109 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11039 `Ca <- (Al<=0.2, K<=1.2, Si<=0) [RHS<=5]` | #11079, #11081, #11101, #11196 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11040 `Ca <- (Al<=0.9, K<=0.3, Si<=0) [RHS<=5]` | #11042, #11043, #11054, #11104 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11154 `Ca <- (Al<=0.3, K<=0, Mg<=1.2) [RHS<=5]` | #11044, #11076, #11207 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11046 `Ca <- (Mg<=1.2, Si<=0.5, Type<=2) [RHS<=5]` | #11143, #11151, #11179, #11212, #11215, #11216, #11230, #11264 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11211 `Ca <- (Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=5]` | #11047, #11067 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11279 `Ca <- (ID<=12, Na<=1, Si<=0.2) [RHS<=5]` | #11048, #11275 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11049 `Ca <- (ID<=12, K<=0.4, Si<=0.3) [RHS<=5]` | #11127, #11282 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11108 `Ca <- (ID<=12, K<=0.1) [RHS<=5]` | #11050, #11137, #11174 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11055 `Ca <- (Al<=0.3, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=5]` | #11183, #11193 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11057 `Ca <- (Al<=0.5, K<=1.2, Na<=0.4, Si<=0.7) [RHS<=5]` | #11058, #11065, #11181, #11191 | sbilanciata × 4 |
| RHS=Ca, soglia 5 | #11226 `Ca <- (K<=0.4, Na<=0.6, Si<=0.9) [RHS<=5]` | #11059, #11068, #11073, #11074 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11060 `Ca <- (Al<=0.4, K<=1.2, Na<=0.5, Si<=0.9) [RHS<=5]` | #11180, #11190 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11061 `Ca <- (Al<=0.3, K<=1.2, Na<=0.9, Si<=1.2) [RHS<=5]` | #11185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11062 `Ca <- (Al<=0.4, K<=1.2, Na<=0.9, Si<=0.7) [RHS<=5]` | #11182, #11192 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11064 `Ca <- (Al<=0.4, K<=1.2, Na<=0.3, Si<=1.2) [RHS<=5]` | #11186, #11197 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11187 `Ca <- (Al<=0.5, Ba<=0, Na<=0.9, Si<=0.3) [RHS<=5]` | #11066, #11198 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11290 `Ca <- (Na<=0.6, Si<=0.2, Type<=1) [RHS<=5]` | #11069, #11131, #11188, #11189, #11199, #11200, #11224 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11234 `Ca <- (K<=0.3, Na<=0.5, Si<=1.1) [RHS<=5]` | #11070, #11238 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11236 `Ca <- (K<=0.2, Na<=0.9, Si<=1.1) [RHS<=5]` | #11071, #11072, #11075, #11077, #11161, #11233, #11235 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 5 | #11148 `Ca <- (K<=0.4, Na<=0.2, Type<=0) [RHS<=5]` | #11082, #11093 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11084 `Ca <- (K<=0.3, Na<=1.1, Si<=1, Type<=0) [RHS<=5]` | #11085, #11122 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11281 `Ca <- (ID<=11, Na<=0.4, Si<=0.8) [RHS<=5]` | #11089, #11172, #11173, #11274 | condizione ridondante × 4 |
| RHS=Ca, soglia 5 | #11252 `Ca <- (Al<=0.3, K<=0.1, Type<=0) [RHS<=5]` | #11091, #11092 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11100 `Ca <- (Al<=0, K<=0.1) [RHS<=5]` | #11204 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11105 `Ca <- (K<=0, Si<=0.5, Type<=0) [RHS<=5]` | #11245 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11106 `Ca <- (ID<=2, K<=0.4) [RHS<=5]` | #11139, #11255 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 5 | #11107 `Ca <- (ID<=4, K<=0.3) [RHS<=5]` | #11157, #11259 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11111 `Ca <- (K<=0.3, Na<=0.1) [RHS<=5]` | #11213, #11225, #11291 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11125 `Ca <- (Al<=0.2, ID<=12, Si<=0.6) [RHS<=5]` | #11112 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11113 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.5) [RHS<=5]` | #11201, #11268, #11284 | condizione ridondante × 3 |
| RHS=Ca, soglia 5 | #11118 `Ca <- (Na<=0.1, Si<=0.5) [RHS<=5]` | #11132 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11119 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=1.2) [RHS<=5]` | #11120, #11271 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11248 `Ca <- (Al<=0.6, K<=0.2, Si<=0.5, Type<=0) [RHS<=5]` | #11121, #11244, #11246, #11247 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11126 `Ca <- (Al<=0.4, ID<=12, Si<=0.5) [RHS<=5]` | #11165, #11253 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11129 `Ca <- (Al<=0.3, ID<=8, Si<=1.2) [RHS<=5]` | #11272 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11231 `Ca <- (K<=1.2, Na<=0.4, Si<=0.4) [RHS<=5]` | #11134, #11292 | sbilanciata × 2 |
| RHS=Ca, soglia 5 | #11136 `Ca <- (ID<=10, K<=1, Mg<=1.2) [RHS<=5]` | #11138, #11140, #11217, #11265 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11254 `Ca <- (Al<=0.5, ID<=1) [RHS<=5]` | #11141 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11142 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.6) [RHS<=5]` | #11208 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11159 `Ca <- (ID<=12, K<=0.4, Na<=0.2) [RHS<=5]` | #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11162 `Ca <- (K<=1, Mg<=1.2, Type<=0) [RHS<=5]` | #11163, #11164, #11169, #11176 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11167 `Ca <- (Mg<=0.4, Na<=0.3, Type<=4) [RHS<=5]` | #11214 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11218 `Ca <- (Al<=1, ID<=12, Mg<=1.2) [RHS<=5]` | #11168, #11270 | condizione ridondante × 2 |
| RHS=Ca, soglia 5 | #11194 `Ca <- (Al<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=5]` | #11249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11229 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5) [RHS<=5]` | #11237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 5 | #11250 `Ca <- (Al<=0.1, K<=0.3, Type<=0) [RHS<=5]` | #11243 | condizione ridondante × 1 |
| RHS=Ca, soglia 5 | #11273 `Ca <- (Al<=0.3, ID<=12, Na<=0.6, Si<=1.2) [RHS<=5]` | #11276 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11447 `Ca <- (K<=0.8, Mg<=1.2, Na<=1.1, Si<=1.2) [RHS<=4]` | #11293, #11310, #11323, #11324, #11332, #11352, #11373, #11380, #11383, #11386, #11413, #11414, #11433, #11434, #11435, #11443, #11444, #11446, #11449, #11468, #11473, #11474, #11481, #11482, #11483, #11492, #11496, #11510, #11512, #11514, #11544, #11557, #11595, #11597 | condizione ridondante × 18; sbilanciata × 16 |
| RHS=Ca, soglia 4 | #11304 `Ca <- (Al<=0.1, Mg<=1.2, Na<=1) [RHS<=4]` | #11295 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11307 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0) [RHS<=4]` | #11296, #11321 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11397 `Ca <- (Na<=0.5, Si<=0) [RHS<=4]` | #11298, #11407, #11412, #11523, #11602 | condizione ridondante × 5 |
| RHS=Ca, soglia 4 | #11299 `Ca <- (Al<=0.1, Na<=0.9, Si<=0.1) [RHS<=4]` | #11340, #11487 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11300 `Ca <- (Al<=0.7, Na<=0, Si<=0.5) [RHS<=4]` | #11363, #11409, #11518, #11519, #11604 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11301 `Ca <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=4]` | #11489 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11410 `Ca <- (Ba<=2, Na<=0.1, Si<=0.2) [RHS<=4]` | #11302, #11520, #11605 | sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11305 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.3) [RHS<=4]` | #11318, #11325, #11586 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11484 `Ca <- (K<=0.8, Mg<=0.7, Si<=1.2, Type<=4) [RHS<=4]` | #11308, #11334, #11385, #11594 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11315 `Ca <- (Mg<=1.2, Si<=0.5, Type<=1) [RHS<=4]` | #11309, #11333, #11338, #11381, #11451, #11469, #11485, #11528, #11552, #11596 | condizione ridondante × 10 |
| RHS=Ca, soglia 4 | #11513 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Si<=0.6) [RHS<=4]` | #11311, #11382, #11450, #11555 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11313 `Ca <- (ID<=3, K<=0.3, Si<=0.9) [RHS<=4]` | #11542 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11314 `Ca <- (ID<=2, K<=0.3, Si<=1.2) [RHS<=4]` | #11539 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11317 `Ca <- (Mg<=1.2, Si<=0.1, Type<=4) [RHS<=4]` | #11339, #11411, #11445, #11517, #11522, #11529, #11553, #11554 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ca, soglia 4 | #11394 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2) [RHS<=4]` | #11319, #11470, #11497 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11440 `Ca <- (ID<=12, Mg<=1.2, Si<=1.2) [RHS<=4]` | #11322, #11441 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11590 `Ca <- (Ba<=2, Mg<=0.4, Na<=0.4, Si<=0.7) [RHS<=4]` | #11326, #11400, #11589 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11390 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=4]` | #11327, #11329, #11593 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11336 `Ca <- (Al<=1, Ba<=1, Mg<=0.3, Si<=0.8) [RHS<=4]` | #11328 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11330 `Ca <- (Al<=0.9, Ba<=2, Mg<=1.2, Si<=0.7) [RHS<=4]` | #11335 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11331 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.7, Si<=0.6) [RHS<=4]` | #11379 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11337 `Ca <- (Al<=1, Ba<=1, Mg<=0.7, Si<=0.7) [RHS<=4]` | #11384, #11387 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11341 `Ca <- (Al<=0.1, K<=0.2, Na<=1.2, Si<=0.2) [RHS<=4]` | #11346, #11369, #11416, #11499 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11525 `Ca <- (K<=0, Na<=0.9, Si<=0.5) [RHS<=4]` | #11344, #11393 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11345 `Ca <- (Al<=0.1, K<=0.2, Na<=1, Si<=0.4) [RHS<=4]` | #11415, #11423, #11502 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11601 `Ca <- (Al<=0.1, Ba<=0, K<=0.1, Na<=0.7, Type<=2) [RHS<=4]` | #11348 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11452 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Na<=0.3, Si<=0.6) [RHS<=4]` | #11349, #11368 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11599 `Ca <- (Al<=0, Ba<=0, K<=0.2, Na<=0.9, Type<=3) [RHS<=4]` | #11350, #11367 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11559 `Ca <- (Ba<=0, ID<=12, Na<=1, Si<=0.2) [RHS<=4]` | #11351 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11353 `Ca <- (K<=0.4, Na<=0.7, Si<=0.5, Type<=0) [RHS<=4]` | #11357, #11426, #11427, #11428 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11359 `Ca <- (K<=0.2, Na<=1, Si<=1.1, Type<=0) [RHS<=4]` | #11354, #11527 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11521 `Ca <- (K<=0.2, Na<=0.3, Si<=0.4) [RHS<=4]` | #11355 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11356 `Ca <- (K<=0.4, Na<=1, Si<=0.3, Type<=0) [RHS<=4]` | #11417, #11418, #11425, #11572 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11360 `Ca <- (K<=0.1, Na<=1.1, Si<=1.1, Type<=0) [RHS<=4]` | #11422 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11361 `Ca <- (K<=0, Na<=0.9, Si<=1.1, Type<=2) [RHS<=4]` | #11432 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11439 `Ca <- (K<=0.1, Na<=0.4, Type<=0) [RHS<=4]` | #11362, #11378 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11364 `Ca <- (Al<=0.1, ID<=11, K<=1.2, Na<=0.3) [RHS<=4]` | #11365, #11376, #11464, #11575 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11477 `Ca <- (ID<=12, K<=0.5, Na<=1.2, Si<=0.2) [RHS<=4]` | #11370, #11551 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11371 `Ca <- (Al<=0, Ba<=0, Na<=0.1, Type<=2) [RHS<=4]` | #11490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11372 `Ca <- (Al<=0.2, Si<=0, Type<=0) [RHS<=4]` | #11388, #11573, #11608 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11438 `Ca <- (K<=1, Mg<=0, Na<=1, Type<=2) [RHS<=4]` | #11374, #11437 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11408 `Ca <- (Ba<=0, Na<=0.6, Si<=0.1) [RHS<=4]` | #11375, #11486 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11391 `Ca <- (K<=0.1, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11436, #11532, #11534, #11562 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11535 `Ca <- (Al<=0.1, ID<=7, K<=1.2, Si<=1) [RHS<=4]` | #11395, #11465 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11587 `Ca <- (Ba<=1, Mg<=0.3, Na<=0.6, Si<=1.2) [RHS<=4]` | #11398 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11399 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.6, Si<=1.2, Type<=5) [RHS<=4]` | #11402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11588 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.6, Si<=0.7) [RHS<=4]` | #11401, #11530 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 4 | #11404 `Ca <- (Al<=0.8, ID<=12, Si<=0) [RHS<=4]` | #11406, #11580, #11582 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11500 `Ca <- (Al<=0.3, Na<=1.2, Si<=0.5, Type<=0) [RHS<=4]` | #11419, #11429, #11430, #11431 | condizione ridondante × 4 |
| RHS=Ca, soglia 4 | #11564 `Ca <- (Al<=0.4, K<=0.8, Mg<=1.2, Na<=1.1) [RHS<=4]` | #11442, #11480, #11495, #11547, #11548, #11549, #11558, #11560, #11561, #11567 | condizione ridondante × 5; sbilanciata × 5 |
| RHS=Ca, soglia 4 | #11493 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.6, Type<=4) [RHS<=4]` | #11448, #11533, #11550, #11556, #11565, #11566, #11568, #11584 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11453 `Ca <- (Al<=0.1, Ba<=0, K<=0.2, Na<=0.4, Si<=0.6) [RHS<=4]` | #11455, #11600 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11491 `Ca <- (Al<=0, Ba<=0, Na<=0.4, Si<=0.5) [RHS<=4]` | #11454, #11516 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11457 `Ca <- (ID<=12, K<=0.1, Na<=1.1) [RHS<=4]` | #11475, #11476 | condizione ridondante × 2 |
| RHS=Ca, soglia 4 | #11466 `Ca <- (Mg<=1.2, Na<=0.1, Type<=4) [RHS<=4]` | #11592 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11563 `Ca <- (Al<=0.5, K<=0.8, Mg<=0.2, Na<=1.1) [RHS<=4]` | #11479, #11494, #11546, #11569 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11488 `Ca <- (Al<=0.1, Ba<=0, Na<=0.1, Si<=0.6) [RHS<=4]` | #11598 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11609 `Ca <- (Na<=0.6, Si<=0.2, Type<=0) [RHS<=4]` | #11498, #11504, #11505 | condizione ridondante × 3 |
| RHS=Ca, soglia 4 | #11511 `Ca <- (Al<=0, Mg<=1.2, Si<=1.2, Type<=4) [RHS<=4]` | #11515 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 4 | #11606 `Ca <- (Na<=0.2, Si<=0.4, Type<=2) [RHS<=4]` | #11526 | condizione ridondante × 1 |
| RHS=Ca, soglia 4 | #11545 `Ca <- (Ba<=2, Mg<=1.2, Si<=0.2, Type<=4) [RHS<=4]` | #11531, #11583 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11540 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=1.2) [RHS<=4]` | #11536, #11578 | sbilanciata × 2 |
| RHS=Ca, soglia 4 | #11537 `Ca <- (Al<=0.2, ID<=11, K<=0.3, Si<=0.9) [RHS<=4]` | #11541 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11611 `Ca <- (Al<=0, ID<=9, Na<=1.2) [RHS<=3]` | #11612, #11796, #11799, #12013, #12212 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11622 `Ca <- (Al<=0.5, Ba<=0, Mg<=0.5, Na<=0.3) [RHS<=3]` | #11613, #11909, #12107, #12256 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12038 `Ca <- (Al<=0.1, Mg<=1, Na<=1) [RHS<=3]` | #11615, #11618, #11675, #11676, #11680, #11681, #11905, #11936, #11937, #11967, #11982, #12073, #12074, #12080, #12199, #12352, #12359, #12382, #12433, #12487, #12488 | condizione ridondante × 21 |
| RHS=Ca, soglia 3 | #11976 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3) [RHS<=3]` | #11616, #11840, #12246 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12208 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.1) [RHS<=3]` | #11617, #12026, #12360, #12399, #12459 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11986 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.2) [RHS<=3]` | #11619, #11624, #11908, #12253 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11962 `Ca <- (Ba<=0, K<=0.8, Mg<=0.3, Na<=0.2) [RHS<=3]` | #11620, #11626, #11640 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12207 `Ca <- (K<=1.2, Mg<=1.2, Na<=0) [RHS<=3]` | #11621, #12040, #12098, #12361, #12362, #12366, #12396 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12227 `Ca <- (K<=1.2, Mg<=0.2, Na<=0.3, Type<=2) [RHS<=3]` | #11625, #11989, #12018, #12276 | sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12160 `Ca <- (Al<=0, ID<=12, K<=0.3, Na<=0.9) [RHS<=3]` | #11628 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12161 `Ca <- (Al<=0.1, ID<=12, K<=0.2, Na<=1.2) [RHS<=3]` | #11629, #11783, #12408, #12412 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12230 `Ca <- (ID<=5, Mg<=1, Si<=1.1) [RHS<=3]` | #11630, #11782, #12108, #12231 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11631 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Si<=1.1) [RHS<=3]` | #12110, #12113, #12115, #12168, #12238 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11633 `Ca <- (ID<=4, Si<=0) [RHS<=3]` | #12211, #12233, #12476 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11634 `Ca <- (ID<=1, Si<=0.4) [RHS<=3]` | #12478 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11637 `Ca <- (Mg<=0.9, Si<=1, Type<=0) [RHS<=3]` | #11635, #11686, #11845, #11881, #12387, #12392, #12393 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11636 `Ca <- (Mg<=0.7, Si<=0, Type<=2) [RHS<=3]` | #12400 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11638 `Ca <- (Mg<=0.1, Si<=1.1, Type<=0) [RHS<=3]` | #12358, #12390, #12398 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11673 `Ca <- (Al<=0, Si<=0.2, Type<=1) [RHS<=3]` | #11639, #11926, #11994 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11762 `Ca <- (Al<=0, Mg<=1.2, Si<=0.8) [RHS<=3]` | #11641, #11948, #12039, #12385, #12496 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12177 `Ca <- (Al<=0.2, Ba<=0, Na<=0.3, Si<=0.5, Type<=1) [RHS<=3]` | #11642 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12322 `Ca <- (ID<=12, K<=1.2, Na<=0.2, Si<=0.5) [RHS<=3]` | #11643, #12012, #12159, #12311, #12315 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12467 `Ca <- (Ba<=0, ID<=10, Na<=0.4, Si<=0.5) [RHS<=3]` | #11645, #11646, #12228 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12469 `Ca <- (Ba<=0, ID<=12, Na<=0.5, Si<=0.3) [RHS<=3]` | #11647, #11649 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12185 `Ca <- (Al<=0.6, Ba<=0, ID<=9, Si<=0.3) [RHS<=3]` | #11648 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12065 `Ca <- (ID<=11, K<=0.2, Si<=0.1) [RHS<=3]` | #11650, #11653, #11712, #12008, #12309, #12318, #12470 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12471 `Ca <- (Ba<=0, ID<=10, Na<=1, Si<=0.2) [RHS<=3]` | #11651, #12472 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11654 `Ca <- (ID<=10, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11873, #12002, #12007 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12071 `Ca <- (ID<=8, K<=0.5, Si<=0.2) [RHS<=3]` | #11655, #11802, #12006, #12316 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11656 `Ca <- (ID<=12, Na<=0.8, Si<=0.2, Type<=0) [RHS<=3]` | #12317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12067 `Ca <- (ID<=12, K<=0.1, Si<=0.3) [RHS<=3]` | #11657, #11711, #12004, #12312, #12324, #12401, #12419, #12422 | condizione ridondante × 8 |
| RHS=Ca, soglia 3 | #12070 `Ca <- (ID<=3, K<=1.2, Si<=0.3) [RHS<=3]` | #11658, #11954, #12323 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11659 `Ca <- (Al<=0.9, K<=0, Na<=0.4, Type<=0) [RHS<=3]` | #11752 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11660 `Ca <- (Al<=0.1, K<=0, Na<=0.9, Type<=2) [RHS<=3]` | #11733 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12128 `Ca <- (K<=0, Na<=1.1, Si<=1, Type<=0) [RHS<=3]` | #11663, #11667, #11728, #11753 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11664 `Ca <- (Al<=0, K<=0.2, Na<=1, Type<=0) [RHS<=3]` | #11931, #11934 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 3 | #11665 `Ca <- (Al<=0.3, K<=0, Na<=1.2, Type<=0) [RHS<=3]` | #11998 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11666 `Ca <- (Al<=0.1, K<=0.1, Na<=1.2, Type<=0) [RHS<=3]` | #11717, #11718, #11743, #11744, #11930, #12000 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12057 `Ca <- (ID<=12, K<=1.2, Mg<=1, Na<=1.1) [RHS<=3]` | #11669, #11671, #11964, #12054, #12055, #12058, #12235, #12237, #12304, #12479 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12234 `Ca <- (ID<=12, Mg<=0.7, Si<=1.1) [RHS<=3]` | #11670, #11786, #11792, #11793, #11875, #12049, #12165, #12321, #12480 | condizione ridondante × 9 |
| RHS=Ca, soglia 3 | #11674 `Ca <- (Al<=0, Si<=0.6, Type<=0) [RHS<=3]` | #11795 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12016 `Ca <- (Ba<=0, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11679, #11882, #11941, #12078 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11938 `Ca <- (Al<=0.9, K<=0, Mg<=1.2, Si<=0.3) [RHS<=3]` | #11682, #12489 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11685 `Ca <- (Ba<=0, ID<=3, Si<=0.3) [RHS<=3]` | #12473 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12274 `Ca <- (K<=1, Mg<=0.4, Na<=1, Si<=1) [RHS<=3]` | #11687, #11689, #11764, #11768, #11778, #11860, #11861, #12219, #12252, #12279 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12427 `Ca <- (Ba<=2, Mg<=0.7, Si<=1, Type<=1) [RHS<=3]` | #11688, #11695, #11696, #12194, #12195, #12327, #12328, #12329, #12330, #12333, #12334, #12337, #12338, #12339 | condizione ridondante × 14 |
| RHS=Ca, soglia 3 | #12289 `Ca <- (K<=1.1, Mg<=0.1, Na<=0.7, Si<=1.2) [RHS<=3]` | #11690, #11775, #11834, #12100 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11692 `Ca <- (Ba<=2, Mg<=0.1, Na<=1.2, Si<=1.2, Type<=1) [RHS<=3]` | #11691, #11890, #11892 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11699 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.6, Si<=1, Type<=3) [RHS<=3]` | #11693, #12331 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12432 `Ca <- (Ba<=2, Mg<=0.7, Si<=0.3, Type<=2) [RHS<=3]` | #11694 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12224 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=3]` | #11698, #12250 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12014 `Ca <- (Ba<=2, Mg<=0.2, Na<=1.2, Si<=0.2) [RHS<=3]` | #11700 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12291 `Ca <- (K<=1.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=3]` | #11701, #11704, #11811, #11871, #11885, #11945, #12403 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12130 `Ca <- (K<=0.1, Na<=0.4, Si<=0.1, Type<=3) [RHS<=3]` | #11703, #12131 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11987 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.5, Na<=0.6) [RHS<=3]` | #11705, #11912, #12445 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12282 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.6, Si<=0.6) [RHS<=3]` | #11706, #11829, #11862, #11863, #12342 | condizione ridondante × 5 |
| RHS=Ca, soglia 3 | #11707 `Ca <- (Al<=0.4, ID<=12, K<=1.2, Na<=1.2, Si<=0.5) [RHS<=3]` | #11709, #12005 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12310 `Ca <- (ID<=11, K<=0.3, Na<=1.2, Si<=0.6) [RHS<=3]` | #11708, #12326 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12068 `Ca <- (ID<=8, K<=0.4, Si<=0.3) [RHS<=3]` | #11710, #11803, #12003, #12418, #12421, #12423 | condizione ridondante × 6 |
| RHS=Ca, soglia 3 | #12313 `Ca <- (ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=3]` | #11713, #11874 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12133 `Ca <- (K<=0.9, Na<=0.2, Si<=0.4, Type<=1) [RHS<=3]` | #11714, #11734, #12172 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11715 `Ca <- (Al<=0.3, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #11738, #12171 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11716 `Ca <- (Al<=0.3, K<=1.2, Na<=0.3, Si<=0.4, Type<=1) [RHS<=3]` | #12173, #12174 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11925 `Ca <- (Al<=0.2, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11719, #11720 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11933 `Ca <- (Al<=0.3, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11721 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11722 `Ca <- (Al<=0.3, K<=0.2, Na<=1.2, Si<=0.6, Type<=0) [RHS<=3]` | #11723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12141 `Ca <- (K<=0.2, Na<=1.2, Si<=0.2, Type<=0) [RHS<=3]` | #11724 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12136 `Ca <- (K<=0.2, Na<=0.3, Si<=1, Type<=0) [RHS<=3]` | #11725, #12397 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12138 `Ca <- (K<=0.2, Na<=0.8, Si<=0.7, Type<=0) [RHS<=3]` | #11726, #11727, #11737, #11742, #12142 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12030 `Ca <- (Na<=0, Si<=0.4, Type<=1) [RHS<=3]` | #11729, #11929 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11730 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.9, Type<=2) [RHS<=3]` | #11732 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12121 `Ca <- (Al<=0.5, K<=0, Na<=0.1, Si<=0.9) [RHS<=3]` | #11731 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12132 `Ca <- (K<=0.1, Na<=0.3, Si<=0.4, Type<=3) [RHS<=3]` | #11735, #11736 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12140 `Ca <- (K<=0.7, Na<=0.9, Si<=0.1, Type<=0) [RHS<=3]` | #11739, #11740, #11741, #11754, #11921, #11928, #12137, #12147 | condizione ridondante × 4; sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12450 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=3]` | #11745, #11919 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11746 `Ca <- (Al<=0.2, K<=1.2, Na<=0.5, Si<=0.1, Type<=1) [RHS<=3]` | #12178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12146 `Ca <- (K<=0.4, Na<=0.4, Si<=0.5, Type<=0) [RHS<=3]` | #11747, #11749, #11750, #11751, #12148 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12149 `Ca <- (K<=0.5, Na<=0.2, Si<=0.5, Type<=0) [RHS<=3]` | #11748, #11917, #11932 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12143 `Ca <- (K<=0.1, Na<=1.2, Si<=0.5, Type<=0) [RHS<=3]` | #11755, #11756, #12139 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11758 `Ca <- (Al<=0.4, Mg<=1.2, Si<=0) [RHS<=3]` | #11759, #11761, #11920, #11942, #11944, #11956, #12129, #12145, #12376, #12381, #12383, #12386, #12395, #12451, #12462, #12463, #12464 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 3 | #11760 `Ca <- (Al<=0.1, Mg<=1.2, Si<=0.1) [RHS<=3]` | #12465 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12266 `Ca <- (K<=0.8, Mg<=1, Na<=1.1, Si<=1) [RHS<=3]` | #11763, #11766, #11769, #11770, #11772, #11777, #11818, #11822, #11826, #11836, #11847, #11852, #11853, #11854, #11855, #11872, #11876, #11879, #11880, #11886, #11887, #12033, #12091, #12095, #12153, #12267, #12268, #12431 | condizione ridondante × 22; sbilanciata × 6 |
| RHS=Ca, soglia 3 | #12275 `Ca <- (K<=1.1, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=3]` | #11765, #11857, #11940, #12034, #12046, #12076, #12190 | condizione ridondante × 5; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11767 `Ca <- (Ba<=1, K<=1.2, Mg<=0, Na<=1.2, Si<=1.1) [RHS<=3]` | #12086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12273 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.7, Si<=0.9) [RHS<=3]` | #11771, #11810, #11812, #11823, #11827, #11835, #11841, #11848, #11849, #11850, #11851, #11856, #11865, #12152, #12154, #12156, #12198, #12204, #12272, #12284, #12290, #12428, #12486 | condizione ridondante × 19; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12021 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.6, Si<=1) [RHS<=3]` | #11773, #11842 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11832 `Ca <- (Al<=1.2, K<=1.1, Mg<=1.2, Na<=1, Si<=0.4) [RHS<=3]` | #11774, #12345, #12349 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12293 `Ca <- (K<=1.2, Mg<=0.2, Na<=1, Si<=0.4) [RHS<=3]` | #11776, #11839, #12106 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11779 `Ca <- (K<=0.2, Na<=0.1, Type<=0) [RHS<=3]` | #12028, #12127 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12229 `Ca <- (ID<=1, Mg<=1.2, Si<=1.1) [RHS<=3]` | #11780, #12052, #12063 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11781 `Ca <- (Al<=1.2, ID<=5, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12048 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12300 `Ca <- (ID<=2, K<=0.3, Na<=1.2) [RHS<=3]` | #11784, #12056, #12059, #12109, #12236 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11785 `Ca <- (Al<=0.5, ID<=8, Mg<=0.9, Na<=1.2) [RHS<=3]` | #12402 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11789 `Ca <- (Al<=1.2, ID<=7, Mg<=1, Na<=0.3) [RHS<=3]` | #11787, #12111 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12232 `Ca <- (ID<=7, Mg<=0.9, Si<=1.1) [RHS<=3]` | #11790, #12404, #12481 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #11791 `Ca <- (Al<=1.2, ID<=9, Mg<=0.7, Na<=1.2) [RHS<=3]` | #11794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12405 `Ca <- (Al<=0.3, ID<=11, K<=1.2, Si<=0.3) [RHS<=3]` | #11797, #12180 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12066 `Ca <- (ID<=12, K<=0.5, Si<=0) [RHS<=3]` | #11798, #11806, #12181, #12188, #12406, #12425, #12426 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #12415 `Ca <- (Al<=0.1, ID<=7, K<=1.2, Si<=0.7) [RHS<=3]` | #11800, #12182 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11801 `Ca <- (Al<=0.2, ID<=11, Si<=0.5, Type<=0) [RHS<=3]` | #12413, #12416, #12417 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12069 `Ca <- (ID<=9, K<=0.5, Si<=0.1) [RHS<=3]` | #11804, #12186 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #11805 `Ca <- (Al<=0.4, ID<=3, Si<=0.5, Type<=0) [RHS<=3]` | #12424 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12042 `Ca <- (Al<=0.7, Mg<=0.2, Na<=0.1) [RHS<=3]` | #11807, #12305 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11808 `Ca <- (Mg<=0.2, Na<=0.2, Type<=0) [RHS<=3]` | #12357 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11819 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.9, Si<=1.2) [RHS<=3]` | #11809, #11844, #12150 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11975 `Ca <- (Al<=0.4, K<=0.2, Mg<=1.2, Na<=1) [RHS<=3]` | #11813, #11814, #11815, #11821, #11903, #11907, #12155, #12205, #12241, #12242, #12244, #12255, #12263, #12372 | condizione ridondante × 14 |
| RHS=Ca, soglia 3 | #11981 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Na<=1.2) [RHS<=3]` | #11816, #11906, #12245, #12247, #12262, #12373, #12483 | condizione ridondante × 7 |
| RHS=Ca, soglia 3 | #11878 `Ca <- (K<=0.2, Mg<=1.2, Si<=1.1, Type<=2) [RHS<=3]` | #11817, #11866, #12043, #12044, #12151, #12225, #12243, #12251, #12271, #12295, #12485 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11820 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.9, Si<=0.6) [RHS<=3]` | #11824, #12493 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12265 `Ca <- (K<=0.9, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=3]` | #11825, #12283 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12285 `Ca <- (K<=1, Mg<=1.2, Na<=0.7, Si<=0.6) [RHS<=3]` | #11828, #11843, #11864, #11877, #12484, #12492, #12495 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12286 `Ca <- (K<=1.1, Mg<=0.3, Na<=1, Si<=0.5) [RHS<=3]` | #11830, #11867, #11868, #11869, #12287 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11831 `Ca <- (Al<=0.6, K<=1.1, Mg<=1.2, Na<=1, Si<=0.5) [RHS<=3]` | #12201, #12494 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12288 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=3]` | #11833, #11858, #11870, #12017, #12099 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12105 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.7, Na<=0.4, Si<=0.6) [RHS<=3]` | #11837, #12347 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11993 `Ca <- (Al<=0.4, K<=1.2, Mg<=0, Na<=0.8) [RHS<=3]` | #11838, #12088, #12089 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12041 `Ca <- (Al<=0.5, Mg<=0.8, Na<=0.1) [RHS<=3]` | #11846, #11988, #12101, #12206, #12294, #12354, #12394, #12458, #12460, #12461 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12429 `Ca <- (Ba<=2, Mg<=0.4, Si<=0.6, Type<=2) [RHS<=3]` | #11859, #12045, #12343, #12348 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12216 `Ca <- (K<=0, Mg<=1.2, Na<=1.2, Type<=2) [RHS<=3]` | #11883, #12280, #12491 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12223 `Ca <- (K<=0.2, Mg<=0.2, Na<=1, Type<=4) [RHS<=3]` | #11884, #11973, #12441, #12442, #12443, #12490 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12351 `Ca <- (Al<=0.5, Mg<=1, Na<=1.1, Type<=0) [RHS<=3]` | #11888, #11889, #12189, #12203, #12239, #12240, #12353, #12379, #12380, #12388, #12482 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 3 | #12220 `Ca <- (K<=0.9, Mg<=0.2, Na<=1.2, Type<=1) [RHS<=3]` | #11891, #12169, #12218, #12249 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11896 `Ca <- (Al<=0.5, Ba<=2, Mg<=0.5, Na<=1.2, Type<=1) [RHS<=3]` | #11893, #11895, #12254 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #11972 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.6, Na<=0.8) [RHS<=3]` | #11894, #11897, #11898, #11899, #12193, #12332, #12335, #12336, #12437, #12446 | condizione ridondante × 10 |
| RHS=Ca, soglia 3 | #11969 `Ca <- (Al<=0.3, K<=1.2, Mg<=0, Na<=0.9) [RHS<=3]` | #11900, #12090, #12438 | condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12365 `Ca <- (Al<=0.2, Mg<=0.7, Na<=0.9, Type<=3) [RHS<=3]` | #11901, #11977, #12093, #12197, #12355, #12364, #12384, #12439, #12466 | sbilanciata × 5; condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11974 `Ca <- (Al<=0.3, K<=0.8, Mg<=0.6, Na<=1.2) [RHS<=3]` | #11902, #11978, #11992, #12436, #12440 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11968 `Ca <- (Al<=0.4, K<=0.6, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11904, #11966, #11980, #11985, #12226, #12434, #12444 | sbilanciata × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 3 | #12258 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.3, Na<=1.2, Type<=1) [RHS<=3]` | #11910, #11911, #11915, #12257, #12259, #12261 | sbilanciata × 6 |
| RHS=Ca, soglia 3 | #11971 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=3]` | #11913, #12260, #12435, #12447 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12217 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=2) [RHS<=3]` | #11914, #11984, #12022, #12096, #12102, #12222, #12248 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12027 `Ca <- (Na<=0.6, Si<=0, Type<=0) [RHS<=3]` | #11916, #11923, #11955, #12126 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #11918 `Ca <- (Al<=0.5, Na<=0.1, Si<=0.4, Type<=1) [RHS<=3]` | #11958 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11922 `Ca <- (Al<=0.1, Na<=0.5, Si<=0.4, Type<=1) [RHS<=3]` | #12119, #12175 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11935 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.4, Si<=0.1) [RHS<=3]` | #11946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12077 `Ca <- (Al<=0.9, Ba<=2, Mg<=0.2, Si<=0.3) [RHS<=3]` | #11939, #12025 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11947 `Ca <- (Al<=0.9, K<=1.2, Mg<=0.2, Si<=0.1) [RHS<=3]` | #11943, #12269 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12075 `Ca <- (Al<=0.1, Ba<=2, Mg<=1.2, Si<=0.5) [RHS<=3]` | #11949, #12455 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11950 `Ca <- (K<=0, Na<=0.4, Si<=0.4) [RHS<=3]` | #12116 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11951 `Ca <- (K<=0, Na<=1.2, Si<=0) [RHS<=3]` | #12050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11952 `Ca <- (K<=0.1, Na<=0.2, Si<=0.4) [RHS<=3]` | #12124 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11953 `Ca <- (ID<=4, Si<=0.2, Type<=0) [RHS<=3]` | #12062 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12144 `Ca <- (K<=1.2, Na<=0.3, Si<=0.2, Type<=1) [RHS<=3]` | #11959, #12170 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #11979 `Ca <- (Al<=1.1, K<=0.1, Mg<=0.2, Na<=1.2) [RHS<=3]` | #11960, #12221 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11961 `Ca <- (Ba<=0, K<=0.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #11965, #11990 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #11963 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.6) [RHS<=3]` | #11991 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11970 `Ca <- (Al<=0.2, K<=1.2, Mg<=1, Na<=0.6) [RHS<=3]` | #12363 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #11995 `Ca <- (Al<=0.3, K<=0, Si<=0.1, Type<=3) [RHS<=3]` | #12117, #12123 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #11999 `Ca <- (Al<=0.3, K<=0.1, Si<=0.3, Type<=0) [RHS<=3]` | #12001 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12010 `Ca <- (Al<=0.1, ID<=12, Na<=1.2, Si<=0.7) [RHS<=3]` | #12411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12475 `Ca <- (ID<=7, Na<=0.3, Si<=0.5) [RHS<=3]` | #12011 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12015 `Ca <- (Ba<=1, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=3]` | #12024, #12104 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12019 `Ca <- (Ba<=2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=3]` | #12087 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12020 `Ca <- (Ba<=2, Mg<=0.2, Na<=0.4, Si<=0.6) [RHS<=3]` | #12278 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12035 `Ca <- (Al<=0.3, Mg<=1, Na<=0.1) [RHS<=3]` | #12449 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12037 `Ca <- (Al<=0.2, Mg<=1, Na<=0.2) [RHS<=3]` | #12356, #12453 | condizione ridondante × 2 |
| RHS=Ca, soglia 3 | #12047 `Ca <- (Ba<=0, K<=0.4, Mg<=0.2, Si<=1.1, Type<=3) [RHS<=3]` | #12202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12053 `Ca <- (ID<=12, K<=1.2, Mg<=1.2, Na<=0.4) [RHS<=3]` | #12303 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12061 `Ca <- (ID<=3, K<=0.2, Si<=0.9) [RHS<=3]` | #12060, #12164 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12064 `Ca <- (ID<=2, K<=0.4, Si<=0.5) [RHS<=3]` | #12214, #12325 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12072 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.4, Si<=0.3) [RHS<=3]` | #12079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12215 `Ca <- (K<=1.2, Mg<=0, Na<=1.2, Type<=1) [RHS<=3]` | #12083, #12085, #12277 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12084 `Ca <- (Al<=0.5, Ba<=2, Mg<=0, Na<=1.2, Si<=1) [RHS<=3]` | #12092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12192 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.7, Si<=0.6, Type<=3) [RHS<=3]` | #12094, #12191 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12270 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=3]` | #12097, #12103, #12281 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 3 | #12114 `Ca <- (Al<=1.2, Ba<=0, ID<=10, Mg<=1.2, Na<=1.1) [RHS<=3]` | #12112, #12167 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12122 `Ca <- (Al<=0.3, K<=0, Na<=1, Si<=0.5) [RHS<=3]` | #12125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12391 `Ca <- (Mg<=1.2, Na<=0.4, Si<=1, Type<=0) [RHS<=3]` | #12135, #12350 | sbilanciata × 2 |
| RHS=Ca, soglia 3 | #12157 `Ca <- (Al<=0.9, ID<=12, K<=0, Na<=1.1) [RHS<=3]` | #12163, #12308, #12320 | sbilanciata × 3 |
| RHS=Ca, soglia 3 | #12162 `Ca <- (Al<=0.9, ID<=7, K<=0, Na<=1.2) [RHS<=3]` | #12319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12176 `Ca <- (Al<=0, Ba<=0, Na<=1, Si<=0.5, Type<=1) [RHS<=3]` | #12497 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12430 `Ca <- (Ba<=1, Mg<=0.7, Si<=0.7, Type<=2) [RHS<=3]` | #12196, #12200, #12341, #12344 | condizione ridondante × 4 |
| RHS=Ca, soglia 3 | #12264 `Ca <- (Al<=0.5, K<=1.2, Mg<=0, Na<=0.7, Type<=4) [RHS<=3]` | #12448 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12302 `Ca <- (ID<=9, K<=0.3, Na<=0) [RHS<=3]` | #12307 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12477 `Ca <- (ID<=12, Na<=0, Si<=0.5) [RHS<=3]` | #12314 | condizione ridondante × 1 |
| RHS=Ca, soglia 3 | #12340 `Ca <- (Al<=1.1, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=5) [RHS<=3]` | #12346 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12367 `Ca <- (Al<=1.2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=3]` | #12368 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12370 `Ca <- (Al<=0.8, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=3]` | #12371 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12389 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.1, Type<=4) [RHS<=3]` | #12452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 3 | #12410 `Ca <- (Al<=0.2, ID<=3, K<=0.3, Si<=0.9) [RHS<=3]` | #12420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12499 `Ca <- (Al<=0.8, ID<=1, Na<=0.2) [RHS<=2]` | #12948, #13801 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12500 `Ca <- (Al<=0, ID<=4, Na<=1.2) [RHS<=2]` | #12509, #12512, #12641, #12643, #13606, #13607, #13610, #13958, #14015, #14021, #14024 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #12501 `Ca <- (Al<=0, ID<=9, Na<=0.1) [RHS<=2]` | #12847, #14023 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12502 `Ca <- (Al<=0.1, ID<=12, Na<=0) [RHS<=2]` | #12579, #12627, #13351, #13582, #14056 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13639 `Ca <- (ID<=4, K<=0.3, Si<=0.2, Type<=0) [RHS<=2]` | #12505, #12853, #13102, #13876, #13961 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12800 `Ca <- (Al<=0.1, ID<=12, Mg<=0.8, Na<=1) [RHS<=2]` | #12506, #12510, #12642, #13696, #13945, #14017 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13640 `Ca <- (ID<=12, K<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #12507, #12514, #12518, #12546, #12630, #12818, #12831, #12834, #13296, #13649, #13888, #13943, #13983, #14065 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13973 `Ca <- (Al<=0.2, ID<=12, K<=0, Si<=0.7) [RHS<=2]` | #12508, #12840 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13953 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Si<=0.4) [RHS<=2]` | #12511, #12551, #12845 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12796 `Ca <- (Al<=0, ID<=12, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12513, #13261, #13262, #14016 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12793 `Ca <- (Al<=0.7, ID<=10, Mg<=0, Na<=1) [RHS<=2]` | #12515 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12795 `Ca <- (Al<=0.6, ID<=12, Mg<=0, Na<=1) [RHS<=2]` | #12516 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12517 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.3) [RHS<=2]` | #12527 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12519 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=1.2, Si<=1.2) [RHS<=2]` | #12590, #12592, #12593, #12824 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12810 `Ca <- (Al<=0.5, ID<=5, Mg<=1, Na<=1) [RHS<=2]` | #12520, #12521, #13559 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12813 `Ca <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.2) [RHS<=2]` | #12522, #13431, #13560 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12524 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.3, Si<=0.3) [RHS<=2]` | #13303 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13948 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12525, #12835, #13304, #13982 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13968 `Ca <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.7) [RHS<=2]` | #12526 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12529 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.2) [RHS<=2]` | #12528, #13314, #13389 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13412 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #12530, #13460 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13335 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.3) [RHS<=2]` | #12531, #12947 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13332 `Ca <- (Al<=0.5, K<=1, Mg<=0.3, Na<=0.3) [RHS<=2]` | #12532, #13214, #13387, #13518, #13635, #13783 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12533 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Na<=1.2) [RHS<=2]` | #13317, #13898 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #12534 `Ca <- (Al<=0.9, Ba<=0, Mg<=1.2, Na<=0) [RHS<=2]` | #12710, #12726, #12746, #12898, #12904, #13213, #13320, #13379, #13401, #13638, #13903 | condizione ridondante × 8; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #12535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1) [RHS<=2]` | #13201, #13925, #14003 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13326 `Ca <- (Al<=0.5, K<=1, Mg<=0.5, Na<=0.1) [RHS<=2]` | #12536, #13211, #13276, #13331, #13900, #14004 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13336 `Ca <- (Al<=0.8, K<=1.1, Mg<=0.1, Na<=0.2) [RHS<=2]` | #12537, #12690, #13219, #13392 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12538 `Ca <- (Al<=0.9, Ba<=1, Mg<=0.3, Na<=0) [RHS<=2]` | #13520 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13419 `Ca <- (Al<=0.5, Mg<=0.3, Na<=0.1) [RHS<=2]` | #12539, #12689, #12727, #13006, #13212, #13221, #13222, #13270, #13325, #13397, #13472, #13637, #13785, #13792, #13907, #13908, #14013, #14026 | condizione ridondante × 18 |
| RHS=Ca, soglia 2 | #13646 `Ca <- (K<=0.2, Si<=0, Type<=0) [RHS<=2]` | #12540, #12545, #12607, #12763, #12764, #12768, #12770, #13224, #13227, #13233, #13266, #13313, #13579 | condizione ridondante × 13 |
| RHS=Ca, soglia 2 | #12541 `Ca <- (Ba<=1, ID<=2, Mg<=0, Si<=0.4) [RHS<=2]` | #13946 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12609 `Ca <- (ID<=10, K<=0.4, Mg<=0, Si<=0.3) [RHS<=2]` | #12542, #12842, #12843, #13910 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12547 `Ca <- (Al<=0.8, Ba<=0, ID<=2, Mg<=1.2, Si<=0.4) [RHS<=2]` | #13981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13954 `Ca <- (Al<=0.2, ID<=8, Mg<=0.9, Si<=0.4) [RHS<=2]` | #12549, #12836 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13963 `Ca <- (Al<=0.8, ID<=12, K<=0.1, Si<=0.1) [RHS<=2]` | #12552, #12839, #13100, #13287, #13341, #13343, #13868, #13882, #13944, #13950 | condizione ridondante × 6; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13692 `Ca <- (Al<=1.2, ID<=12, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #12553, #12555, #13682, #13691, #13741, #13747 | sbilanciata × 6 |
| RHS=Ca, soglia 2 | #13437 `Ca <- (ID<=7, K<=1, Mg<=1, Na<=0.7) [RHS<=2]` | #12554, #12639, #13436, #13446, #13448, #13687, #13744 | condizione ridondante × 4; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12798 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2) [RHS<=2]` | #12556, #12644, #12814, #13301, #13536, #13548, #13625, #13657, #13684, #13739, #13815 | condizione ridondante × 10; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13694 `Ca <- (Al<=1.2, ID<=12, K<=0.4, Mg<=1.2, Na<=0.3) [RHS<=2]` | #12557, #12558, #12647, #13658, #13750 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #12559 `Ca <- (ID<=10, K<=0.3, Mg<=1.2, Na<=0.5, Type<=0) [RHS<=2]` | #13701 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13442 `Ca <- (ID<=9, K<=0.6, Mg<=0.1, Na<=1) [RHS<=2]` | #12560, #13428 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13693 `Ca <- (Al<=0.7, ID<=10, K<=0.4, Mg<=1.2, Na<=1) [RHS<=2]` | #12561, #12591 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13433 `Ca <- (ID<=9, K<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #12562, #13615, #13713, #13754 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12563 `Ca <- (ID<=12, K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #13746 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12802 `Ca <- (Al<=0.5, ID<=12, Mg<=0.7, Na<=0.5) [RHS<=2]` | #12564, #13702, #13703, #13704, #13706, #13753, #13812 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12808 `Ca <- (Al<=0.3, ID<=10, Mg<=0.7, Na<=1) [RHS<=2]` | #12565, #13555, #13710, #13811 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12801 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=1) [RHS<=2]` | #12566, #12654, #13546, #13695, #13697, #13700, #13808 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #12567 `Ca <- (Ba<=1, Mg<=0.2, Na<=0, Type<=2) [RHS<=2]` | #12580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12603 `Ca <- (Al<=0.1, Si<=0, Type<=0) [RHS<=2]` | #12568, #12569, #12950, #12951, #13568 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13563 `Ca <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.4) [RHS<=2]` | #12570, #12571, #12760, #12829 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13575 `Ca <- (Al<=0.1, K<=0, Na<=0.6, Si<=0.5) [RHS<=2]` | #12572, #12780, #12830 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12574 `Ca <- (Ba<=1, Fe<=0, ID<=12, Na<=0.5, Si<=0.1, Type<=0) [RHS<=2]` | #12573, #13236 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13254 `Ca <- (Fe<=0, ID<=9, K<=1.2, Na<=0.5, Si<=0.2) [RHS<=2]` | #12575 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14054 `Ca <- (Ba<=0, ID<=9, Na<=0.4, Si<=0.2) [RHS<=2]` | #12577, #12578, #12632, #13339, #13877 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13804 `Ca <- (ID<=2, K<=0.3, Na<=0.2) [RHS<=2]` | #12581, #13363, #13887, #14057 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13561 `Ca <- (Al<=1.2, K<=0, Na<=0.3, Si<=0.1) [RHS<=2]` | #12583, #13569, #13624 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12585 `Ca <- (ID<=12, K<=0.6, Mg<=1.2, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12587, #12589, #12825, #12827, #13889 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13688 `Ca <- (Al<=0.8, ID<=12, K<=0.2, Mg<=1.2, Na<=1) [RHS<=2]` | #12586, #12588, #12823, #12826, #12828, #13103, #13260, #13890, #13891 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12594 `Ca <- (Al<=0, Na<=0.1, Type<=0) [RHS<=2]` | #12596, #12777 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12595 `Ca <- (Al<=0.1, Na<=0, Type<=1) [RHS<=2]` | #12602 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12597 `Ca <- (Al<=0, K<=0.1, Na<=1.1, Type<=0) [RHS<=2]` | #12769, #13311 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12598 `Ca <- (Al<=0.1, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #12776 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13251 `Ca <- (K<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #12599 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12790 `Ca <- (K<=0.1, Na<=0, Type<=0) [RHS<=2]` | #12601 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12604 `Ca <- (ID<=10, K<=0, Mg<=0, Si<=0.4) [RHS<=2]` | #12606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13252 `Ca <- (K<=0, Na<=0.3, Si<=0) [RHS<=2]` | #12608, #12759, #12765, #13581 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12610 `Ca <- (ID<=10, K<=1.2, Mg<=0, Si<=0.2) [RHS<=2]` | #12844 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12869 `Ca <- (Al<=0.6, K<=0.8, Mg<=1.2, Na<=1.2, Si<=0.2) [RHS<=2]` | #12612, #12669, #12867, #12893, #12894, #12918, #13022, #13139, #13140, #13591, #13837 | condizione ridondante × 6; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13230 `Ca <- (Al<=0.4, Na<=0.5, Si<=0, Type<=2) [RHS<=2]` | #12613, #12615, #12620, #12623, #12692, #12701, #12750, #12775, #12891, #12927, #12928, #12929, #12931, #12963, #12967, #12968, #12969, #12970, #13005, #13079, #13096, #13143, #13165, #13180, #13231, #13242, #13245, #13268, #13371, #13374, #13375, #13385, #13422, #13427, #13505, #13506, #13527, #13578, #13661, #13667, #13668, #13669, #13670, #13671, #13672, #13677, #13795, #13799, #13800, #13936, #13940, #13986, #14041, #14045, #14066, #14088, #14089 | condizione ridondante × 39; a parità di distanza, si tiene la prima nell'ordine del file × 18 |
| RHS=Ca, soglia 2 | #13528 `Ca <- (Al<=0, Ba<=0, Mg<=1.2, Si<=1) [RHS<=2]` | #12614, #12617, #12621, #12622, #12917, #12957, #13247, #13250, #13517, #13666 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13523 `Ca <- (Al<=0.8, Ba<=0, Mg<=1, Si<=0.1) [RHS<=2]` | #12616, #12873, #13142, #13144, #13496, #13665, #13679, #14074 | condizione ridondante × 8 |
| RHS=Ca, soglia 2 | #13529 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1) [RHS<=2]` | #12618, #12619, #13485, #13588, #13662 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13249 `Ca <- (Al<=0.9, K<=0.3, Mg<=0, Si<=0.2) [RHS<=2]` | #12624, #12936, #14091 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13370 `Ca <- (Ba<=0, Mg<=0, Na<=1.2, Si<=0.2) [RHS<=2]` | #12625, #13423, #13531 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13108 `Ca <- (ID<=12, K<=0, Na<=1.2, Si<=0.8, Type<=0) [RHS<=2]` | #12628, #12629, #12638, #13110, #13648, #13686, #13690, #13743 | sbilanciata × 8 |
| RHS=Ca, soglia 2 | #13875 `Ca <- (ID<=9, K<=0.3, Na<=0.5, Si<=0.2) [RHS<=2]` | #12633, #13342 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13613 `Ca <- (Al<=0.4, ID<=9, K<=0.1, Na<=0.8) [RHS<=2]` | #12634, #13870 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12648 `Ca <- (Al<=1.1, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #12635, #12637, #12650, #13107 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12636 `Ca <- (Al<=0.4, ID<=11, K<=0.1, Na<=0.8, Si<=0.9) [RHS<=2]` | #12645, #14020 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13609 `Ca <- (Al<=0.1, ID<=9, K<=0.1, Na<=1) [RHS<=2]` | #12640, #12803 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13605 `Ca <- (Al<=0.4, ID<=12, K<=0, Na<=1.1) [RHS<=2]` | #12646, #12841 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12649 `Ca <- (Al<=0.1, ID<=9, K<=1.2, Na<=0.5, Si<=0.5) [RHS<=2]` | #13263 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13872 `Ca <- (ID<=6, K<=0, Na<=1.2, Si<=1) [RHS<=2]` | #12652, #13109 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12747 `Ca <- (Ba<=0, K<=0.1, Mg<=1.2, Na<=0.9, Si<=1.2) [RHS<=2]` | #12655, #13051 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13490 `Ca <- (Al<=0.6, Ba<=0, Mg<=1.2, Na<=1, Si<=0.6) [RHS<=2]` | #12656, #12657, #12658, #12666, #12731, #12732, #12733, #13031, #13034, #13038, #13043, #13456, #13495, #13504, #13817, #13853 | condizione ridondante × 10; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #13825 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=1.2, Si<=0.5, Type<=4) [RHS<=2]` | #12659 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13828 `Ca <- (Al<=1.1, Ba<=1, Mg<=0, Na<=0.9, Si<=0.8, Type<=4) [RHS<=2]` | #12660, #13047, #13823, #13824, #13826, #13827, #13829, #13830 | sbilanciata × 7; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13467 `Ca <- (Al<=1, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1) [RHS<=2]` | #12661, #12662, #12663, #12665, #12703, #12708, #12725, #12755, #13028, #13058, #13062, #13402, #13404, #13462, #13820, #13839, #13861 | condizione ridondante × 12; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13818 `Ca <- (Al<=0.5, Ba<=1, Mg<=0.5, Na<=0.9, Si<=0.8, Type<=3) [RHS<=2]` | #12664 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13508 `Ca <- (Al<=1.2, Ba<=0, Mg<=0.6, Na<=1, Si<=0.7) [RHS<=2]` | #12667, #12749, #13500 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13373 `Ca <- (Ba<=0, Mg<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #12668, #13141, #13463, #13473, #13512 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13845 `Ca <- (Al<=0.4, Ba<=2, Mg<=0.3, Na<=1.2, Si<=0.2, Type<=4) [RHS<=2]` | #12670, #13136 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13239 `Ca <- (Al<=0.3, K<=0.2, Mg<=1, Si<=0.2) [RHS<=2]` | #12671, #13848 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13049 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.7) [RHS<=2]` | #12672 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13041 `Ca <- (Al<=0.8, Ba<=1, K<=1, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=2]` | #12673, #13025 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13488 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=1.2, Si<=0.7) [RHS<=2]` | #12674 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12739 `Ca <- (Ba<=0, K<=0.8, Mg<=0.7, Na<=1, Si<=0.7) [RHS<=2]` | #12675, #12743, #13050, #13055, #13056, #13172, #13174, #13175, #13501, #13503, #13819, #13856, #13857 | condizione ridondante × 10; sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13077 `Ca <- (K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.6, Type<=0) [RHS<=2]` | #12676, #12707, #12954, #12977, #12978 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13074 `Ca <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=2]` | #12677, #13115 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12678 `Ca <- (Ba<=0, Mg<=0.7, Na<=1.2, Si<=1, Type<=0) [RHS<=2]` | #12991, #13849, #13855, #13862, #13867 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12724 `Ca <- (Ba<=1, K<=1, Mg<=1.2, Na<=0.2, Si<=0.4) [RHS<=2]` | #12679, #13396 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12887 `Ca <- (Al<=0.5, K<=1.1, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #12680, #12712 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13932 `Ca <- (Al<=0.7, Mg<=0.9, Si<=0.2, Type<=0) [RHS<=2]` | #12681, #12685, #12693, #12700, #12971, #12972, #12989, #13196, #13987, #14082 | condizione ridondante × 8; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13630 `Ca <- (Ba<=0, K<=0.9, Mg<=0.1, Na<=0.7, Type<=2) [RHS<=2]` | #12682, #13205, #13207, #13771, #13831, #13916 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12730 `Ca <- (Ba<=0, K<=1.2, Mg<=0, Na<=1.2, Si<=0.9) [RHS<=2]` | #12683, #12684, #12716, #12717, #13019, #13020, #13513, #13833, #13834 | sbilanciata × 4; condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13369 `Ca <- (Ba<=1, Mg<=0.2, Na<=0.2, Si<=0.6) [RHS<=2]` | #12687, #12722, #12856, #13479 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13386 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.2, Si<=1) [RHS<=2]` | #12691, #12751, #13393, #13394, #13859, #13860 | condizione ridondante × 6 |
| RHS=Ca, soglia 2 | #13193 `Ca <- (K<=1.2, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=2]` | #12694, #12704, #12974, #13083, #13931, #13985 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13737 `Ca <- (K<=1.2, Mg<=1.2, Na<=0, Type<=0) [RHS<=2]` | #12695, #13206, #13904 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12696 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.4, Si<=0.8, Type<=0) [RHS<=2]` | #13090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12697 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=2]` | #13095 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13383 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.6, Si<=0.4) [RHS<=2]` | #12698, #12742, #13173, #13487, #13507 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #12702 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.8, Si<=0.4, Type<=2) [RHS<=2]` | #12748 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12753 `Ca <- (Ba<=0, K<=1.2, Mg<=0.5, Na<=0.3, Si<=1.1) [RHS<=2]` | #12705, #12757 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13327 `Ca <- (Al<=0.8, K<=0.4, Mg<=0.3, Na<=0.2) [RHS<=2]` | #12706, #12754, #13273, #13629, #13633, #13765, #13767, #13858, #14006 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12709 `Ca <- (Ba<=0, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12979 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12899 `Ca <- (Al<=1.2, K<=1, Mg<=1.2, Na<=0.2, Si<=0.5) [RHS<=2]` | #12711, #12942, #13134, #13843 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12713 `Ca <- (Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=1.2) [RHS<=2]` | #13054, #13064 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12912 `Ca <- (Al<=0.7, K<=0.1, Mg<=1.2, Na<=0.6, Si<=1.1) [RHS<=2]` | #12714, #12913, #13127 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12738 `Ca <- (Ba<=0, K<=0.2, Mg<=0.5, Na<=1, Si<=1.2) [RHS<=2]` | #12715, #13017, #13018, #13059, #13398 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12718 `Ca <- (Ba<=1, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.1) [RHS<=2]` | #12874 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12719 `Ca <- (Ba<=1, K<=1.2, Mg<=0.4, Na<=0.2, Si<=0.2) [RHS<=2]` | #12933 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12720 `Ca <- (Ba<=1, K<=1.1, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=2]` | #13164, #13852 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14039 `Ca <- (Al<=0.5, Mg<=1.2, Na<=0.1, Si<=0.3) [RHS<=2]` | #12721, #12934, #14047 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12723 `Ca <- (Ba<=1, K<=1.1, Mg<=1.2, Na<=0.2, Si<=0.2) [RHS<=2]` | #12877, #12921, #12926, #13169, #13395, #13475 | sbilanciata × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12728 `Ca <- (Ba<=0, K<=0.1, Mg<=0.7, Na<=1, Si<=1.2) [RHS<=2]` | #13037, #13052, #13053 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13377 `Ca <- (Ba<=0, Mg<=0.5, Na<=0.6, Si<=0.9) [RHS<=2]` | #12729, #12890, #12910, #12935, #13125, #13126, #13128, #13133, #13159, #13171, #13376, #13484 | condizione ridondante × 11; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12734 `Ca <- (Ba<=0, K<=0.9, Mg<=0.7, Na<=0.3, Si<=1.1) [RHS<=2]` | #12905, #13035, #13189, #13491, #13863 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12736 `Ca <- (Ba<=0, K<=0.5, Mg<=0.9, Na<=0.3, Si<=1.1) [RHS<=2]` | #12735, #12737, #12906, #12907, #12908, #12909, #12938, #13013, #13036, #13120, #13124, #13492, #13493 | sbilanciata × 9; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12895 `Ca <- (Al<=0.8, K<=0.1, Mg<=1.2, Na<=0.4, Si<=1.1) [RHS<=2]` | #12740, #12896, #13016 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13382 `Ca <- (Ba<=0, Mg<=0.6, Na<=0.4, Si<=0.6) [RHS<=2]` | #12741 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12923 `Ca <- (Al<=0.9, K<=0.8, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=2]` | #12744, #12940, #12941, #12943, #13057, #13170, #13176, #13187, #13499, #13502 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12745 `Ca <- (Ba<=1, K<=1.2, Mg<=0.6, Na<=0, Si<=1.1) [RHS<=2]` | #13511 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13380 `Ca <- (Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.8) [RHS<=2]` | #12752, #12961, #12992, #12993, #12994, #13381, #13391 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13777 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.3, Na<=0.5, Type<=2) [RHS<=2]` | #12756, #13636 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13246 `Ca <- (Al<=0.8, K<=0, Mg<=1.2, Si<=0.1) [RHS<=2]` | #12758 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13564 `Ca <- (Al<=0.2, K<=0, Na<=0.7, Si<=0.3) [RHS<=2]` | #12761 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13585 `Ca <- (K<=0.2, Na<=0, Si<=0.1, Type<=2) [RHS<=2]` | #12762, #12952, #13622, #13796 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13566 `Ca <- (Al<=0.2, K<=0.1, Na<=0, Si<=0.4) [RHS<=2]` | #12766, #12767, #12782, #13623 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12771 `Ca <- (Al<=0.1, K<=0.1, Na<=0.5, Si<=0.4, Type<=2) [RHS<=2]` | #12774 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13570 `Ca <- (Al<=0.5, K<=0, Na<=0.3, Si<=0.2) [RHS<=2]` | #12772 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12779 `Ca <- (Al<=0.5, K<=0, Na<=0.4, Si<=0.5, Type<=2) [RHS<=2]` | #12781 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13572 `Ca <- (Al<=0.2, K<=0, Na<=0.1, Si<=0.9) [RHS<=2]` | #12783, #12785 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13574 `Ca <- (Al<=0.2, K<=0, Na<=0.4, Si<=0.6) [RHS<=2]` | #12784 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13308 `Ca <- (Al<=0.1, K<=0.1, Si<=0.4, Type<=0) [RHS<=2]` | #12786 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12787 `Ca <- (Al<=0.4, K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #12788, #12789 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12791 `Ca <- (ID<=12, K<=0.1, Na<=0.1, Type<=0) [RHS<=2]` | #13307, #13577, #13603 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13726 `Ca <- (Al<=0.5, ID<=1, Si<=1.1) [RHS<=2]` | #12797, #13955, #13974, #13979 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12799 `Ca <- (Al<=0.5, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13685, #13689, #13745 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12804 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13264, #14018 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12805 `Ca <- (Al<=0.5, ID<=6, Mg<=0.9, Na<=1) [RHS<=2]` | #13707, #13809 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12806 `Ca <- (Al<=0.5, ID<=10, Mg<=0.7, Na<=0.7) [RHS<=2]` | #12807, #13708, #13709, #13711, #13810 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12812 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Na<=0.1) [RHS<=2]` | #13305 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12815 `Ca <- (Al<=0.5, ID<=8, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13748 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12816 `Ca <- (Al<=0.3, ID<=8, Mg<=0.9, Na<=1) [RHS<=2]` | #13544, #13715, #13716, #13814 | condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #12817 `Ca <- (Al<=0.7, ID<=12, Mg<=1.2, Na<=0) [RHS<=2]` | #13306, #13539 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12854 `Ca <- (Al<=0.7, ID<=3, Si<=0.2, Type<=0) [RHS<=2]` | #12820 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13803 `Ca <- (ID<=1, K<=0.3, Na<=1.2) [RHS<=2]` | #12821, #12848, #12849, #12850, #13282, #13294, #13429, #13430, #13535, #13641, #13683, #13738, #13980, #14092, #14093, #14094 | condizione ridondante × 16 |
| RHS=Ca, soglia 2 | #13642 `Ca <- (ID<=3, K<=0, Si<=0.9, Type<=0) [RHS<=2]` | #12822 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13975 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.4) [RHS<=2]` | #12832, #13947, #14095 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12833 `Ca <- (Al<=1.2, ID<=12, K<=0, Mg<=0, Si<=0.6) [RHS<=2]` | #13909 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12837 `Ca <- (Al<=0.8, ID<=9, K<=1.2, Mg<=1.2, Si<=0.1) [RHS<=2]` | #14064 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13969 `Ca <- (Al<=0.8, ID<=8, K<=0.1, Si<=0.3) [RHS<=2]` | #12838, #13285, #13869, #13942, #14062, #14063 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13361 `Ca <- (Al<=0.1, ID<=4, Na<=1.2, Si<=0.5) [RHS<=2]` | #12851, #13647, #13960 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13719 `Ca <- (Al<=0, ID<=5, Si<=0.2) [RHS<=2]` | #12852, #12855, #13359, #13723 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12857 `Ca <- (Al<=0.7, K<=1.2, Mg<=0, Na<=0.6, Si<=1.2) [RHS<=2]` | #13452 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12919 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=2]` | #12858, #13167 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12859 `Ca <- (Al<=0.7, K<=1.2, Mg<=0.1, Na<=0.6, Si<=0.3) [RHS<=2]` | #13008 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12860 `Ca <- (Al<=0.7, K<=1.1, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #13046, #13060 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12862 `Ca <- (Al<=1.1, K<=0, Mg<=1.2, Na<=0.6, Si<=1.1) [RHS<=2]` | #13010, #13011 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12864 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=1.2, Si<=0.3) [RHS<=2]` | #12863, #14071, #14077 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13241 `Ca <- (Al<=0.8, K<=0, Mg<=1, Si<=0.2) [RHS<=2]` | #12866 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12868 `Ca <- (Al<=1.2, K<=0.8, Mg<=1.2, Na<=1.2, Si<=0) [RHS<=2]` | #12932, #13181, #13594 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12872 `Ca <- (Al<=0.7, K<=0.4, Mg<=0.9, Na<=1.2, Si<=0.3) [RHS<=2]` | #12870, #12897, #12915, #12916, #12925, #13012, #13023, #13042, #13129, #13131, #13146, #13186, #13593, #13598, #13835, #13838, #14067 | condizione ridondante × 11; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #13941 `Ca <- (Al<=0.2, Mg<=0.9, Si<=0.3, Type<=1) [RHS<=2]` | #12871, #13021, #13130, #13836, #14073, #14075, #14084 | condizione ridondante × 7 |
| RHS=Ca, soglia 2 | #14033 `Ca <- (Al<=0.2, Mg<=0.2, Na<=0.5, Si<=0.8) [RHS<=2]` | #12875, #12985 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12876 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.7) [RHS<=2]` | #13474 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #12889 `Ca <- (Al<=1.2, K<=1.1, Mg<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #12878, #12888, #13135, #13457, #13476 | sbilanciata × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12879 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.4) [RHS<=2]` | #13039 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12880 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.2, Na<=0.4, Si<=0.1) [RHS<=2]` | #12885, #13478, #13481 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13530 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12881 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12882 `Ca <- (Al<=1.1, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=2]` | #12937, #13480, #13482 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13238 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=2]` | #12883, #13138, #13147 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12884 `Ca <- (Al<=0.5, K<=1.2, Mg<=1.2, Na<=0.3, Si<=0.1) [RHS<=2]` | #13847 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13321 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.3, Na<=0.4) [RHS<=2]` | #12892, #12939 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12903 `Ca <- (Al<=0.7, K<=0.4, Mg<=1.2, Na<=0.6, Si<=0.7) [RHS<=2]` | #12900, #12902, #13121, #13123, #13157 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13489 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=1, Si<=0.7) [RHS<=2]` | #12901, #13030, #13851 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #12911 `Ca <- (Al<=0.1, K<=1, Mg<=1.2, Na<=0.6, Si<=1.2) [RHS<=2]` | #12960, #12984, #13156, #13822 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #12914 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=1.2, Si<=0.1) [RHS<=2]` | #13137, #13166, #13846 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12920 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.6) [RHS<=2]` | #13045 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14049 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.6, Si<=0.2) [RHS<=2]` | #12922, #13244, #13522 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13663 `Ca <- (Al<=0.8, Ba<=1, Mg<=0.7, Si<=0.3, Type<=1) [RHS<=2]` | #12924, #13182, #13183, #13184, #13185, #13675, #13676, #14072 | sbilanciata × 4; condizione ridondante × 4 |
| RHS=Ca, soglia 2 | #13417 `Ca <- (Al<=0.6, Mg<=0.6, Na<=0) [RHS<=2]` | #12930 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12944 `Ca <- (Al<=0.9, K<=0.8, Mg<=0.5, Na<=0.4, Si<=0.8) [RHS<=2]` | #13014, #13015, #13188 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #12945 `Ca <- (Al<=1.2, K<=0, Mg<=0.3, Na<=0.3, Si<=1.2) [RHS<=2]` | #13786 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14031 `Ca <- (Al<=0.2, Mg<=1, Na<=0.1, Si<=1.2) [RHS<=2]` | #12946, #14044 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13730 `Ca <- (K<=0.2, Mg<=1.2, Na<=0.6, Type<=0) [RHS<=2]` | #12955, #12959, #13081, #13082, #13084, #13087, #13119, #13153, #13178, #13780, #13850 | condizione ridondante × 11 |
| RHS=Ca, soglia 2 | #13248 `Ca <- (Al<=0.1, K<=0.4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #12958, #12966, #13029, #13237, #13934 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #14036 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.6, Si<=0.2) [RHS<=2]` | #12965 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13194 `Ca <- (K<=0.4, Mg<=0.9, Si<=0.3, Type<=0) [RHS<=2]` | #12973, #13078, #13195, #13425, #13426, #13937, #13939, #13988, #14076, #14081, #14083, #14086 | condizione ridondante × 8; sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13092 `Ca <- (K<=0.4, Mg<=0.9, Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #12975, #13088, #13089, #13093, #13149, #13151, #13154, #13158, #13161, #13162, #13163, #13177, #13179, #13763, #13782 | condizione ridondante × 9; sbilanciata × 6 |
| RHS=Ca, soglia 2 | #12981 `Ca <- (Al<=0.3, Mg<=1, Na<=1.2, Si<=1.1, Type<=0) [RHS<=2]` | #12976, #12980, #13150, #13821 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13897 `Ca <- (Al<=0.2, Mg<=0.3, Na<=0.6, Type<=3) [RHS<=2]` | #12983 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #12986 `Ca <- (Al<=0.7, Mg<=1.2, Na<=0.4, Si<=0.3, Type<=0) [RHS<=2]` | #12987, #12988 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13097 `Ca <- (K<=1.1, Mg<=0.7, Na<=0.3, Si<=1.2, Type<=0) [RHS<=2]` | #12990, #13091 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #12999 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0.3, Si<=0.3, Type<=4) [RHS<=2]` | #13000 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13798 `Ca <- (K<=1.1, Mg<=1.2, Na<=0.1, Si<=0.1) [RHS<=2]` | #13002, #13080 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #14046 `Ca <- (Al<=0.7, Mg<=0.4, Na<=0, Si<=0.8) [RHS<=2]` | #13004 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13027 `Ca <- (Al<=1.1, Ba<=1, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=2]` | #13007, #13009, #13844 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13840 `Ca <- (Al<=0.2, Ba<=1, Mg<=0.2, Na<=0.9, Si<=0.8, Type<=4) [RHS<=2]` | #13024, #13048, #13866 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14068 `Ca <- (Al<=0.8, K<=0.3, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=2]` | #13026, #13595, #13674 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13384 `Ca <- (Ba<=0, Mg<=1.2, Na<=0.4, Si<=0.4) [RHS<=2]` | #13032 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13040 `Ca <- (Al<=0.6, Ba<=1, K<=1, Mg<=1.2, Na<=0.9, Si<=0.4) [RHS<=2]` | #13033, #13122 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #14009 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.1, Na<=0.9) [RHS<=2]` | #13044 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13519 `Ca <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=1.2, Si<=1.2) [RHS<=2]` | #13063, #13832 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13291 `Ca <- (Al<=0.8, Fe<=0, ID<=2, Si<=0.2) [RHS<=2]` | #13067, #13253 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13406 `Ca <- (Al<=0.8, Fe<=0, ID<=1, K<=0.4, Si<=1.1) [RHS<=2]` | #13069, #13256, #13533, #14051 | sbilanciata × 4 |
| RHS=Ca, soglia 2 | #13071 `Ca <- (Ba<=1, Fe<=0, ID<=1, Na<=0.7, Si<=1.1) [RHS<=2]` | #13255 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13075 `Ca <- (K<=1.1, Mg<=0.7, Na<=1.2, Si<=1, Type<=0) [RHS<=2]` | #13073, #13076, #13085, #13098, #13114, #13116, #13117, #13118, #13152, #13160, #13191, #13192, #13390, #13400, #13779 | condizione ridondante × 10; sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13586 `Ca <- (K<=0, Na<=1.1, Si<=0.6, Type<=0) [RHS<=2]` | #13086, #13094, #13587, #13770, #13781, #14079, #14080 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13733 `Ca <- (K<=0.4, Mg<=0.1, Na<=1, Type<=0) [RHS<=2]` | #13099, #13190, #13732, #13778, #13790 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13101 `Ca <- (ID<=12, K<=1.2, Na<=0.4, Si<=0.2, Type<=0) [RHS<=2]` | #13340, #13348, #13349 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13881 `Ca <- (ID<=9, K<=1.2, Na<=0.2, Si<=0.3) [RHS<=2]` | #13105, #13283 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13106 `Ca <- (ID<=12, K<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=2]` | #13347 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13494 `Ca <- (Al<=0.3, Ba<=0, Mg<=1.2, Na<=0.3, Si<=1.2) [RHS<=2]` | #13132 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13240 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1) [RHS<=2]` | #13145, #14070 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13756 `Ca <- (Al<=1.2, K<=0.4, Mg<=0.3, Na<=0.3, Type<=2) [RHS<=2]` | #13148 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13769 `Ca <- (Al<=0.2, K<=0.2, Mg<=1.2, Na<=1, Type<=0) [RHS<=2]` | #13155 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13319 `Ca <- (Al<=0.4, K<=1.1, Mg<=0.2, Na<=0.6) [RHS<=2]` | #13168, #13854 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13204 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Na<=0.6, Type<=2) [RHS<=2]` | #13197, #13454 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13728 `Ca <- (K<=1.2, Mg<=0.3, Na<=0.2, Type<=0) [RHS<=2]` | #13198, #13787, #13895 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13896 `Ca <- (Al<=0.5, Mg<=0.3, Na<=1, Type<=0) [RHS<=2]` | #13199, #13755, #13773, #13774, #13791 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #14002 `Ca <- (Al<=0.4, Ba<=1, K<=1, Mg<=0.3, Na<=0.9) [RHS<=2]` | #13200, #13202, #13923, #13924, #13927, #13997 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13464 `Ca <- (Al<=1.2, Ba<=1, Mg<=0, Na<=0.3, Si<=1.2) [RHS<=2]` | #13203, #13465, #13466 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13998 `Ca <- (Al<=0.5, Ba<=0, K<=0.7, Mg<=0.1, Na<=1) [RHS<=2]` | #13208, #13632, #13917, #13919, #13920, #13922 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13628 `Ca <- (Ba<=0, K<=1.2, Mg<=0.2, Na<=0.3, Type<=0) [RHS<=2]` | #13209, #13218 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13735 `Ca <- (K<=0.9, Mg<=0.2, Na<=0.5, Type<=0) [RHS<=2]` | #13210, #13776, #13788 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13333 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13215, #13784, #14005 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #14011 `Ca <- (Al<=0.4, Ba<=1, K<=1.2, Mg<=0, Na<=0.9) [RHS<=2]` | #13216, #13471 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13901 `Ca <- (Al<=0.2, Mg<=0.1, Na<=0.6, Type<=4) [RHS<=2]` | #13217, #13318, #13459, #13461, #14012, #14032 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13337 `Ca <- (Al<=0.5, K<=1.1, Mg<=0.1, Na<=0.6) [RHS<=2]` | #13220, #13921, #13996 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13449 `Ca <- (ID<=3, K<=1.2, Si<=0) [RHS<=2]` | #13223, #13257, #13258, #13259, #13292, #13346, #13358, #13360, #13405, #13407, #13408, #13409, #13626, #13627, #13717, #13879 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13225 `Ca <- (Al<=0.3, Na<=0, Si<=0.3, Type<=2) [RHS<=2]` | #13226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13229 `Ca <- (Al<=0.5, Na<=0.1, Si<=0, Type<=2) [RHS<=2]` | #13267, #13350, #13580, #13584, #14055 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13602 `Ca <- (Al<=0, ID<=9, K<=1.2, Na<=0.5) [RHS<=2]` | #13265, #13962, #14019, #14022 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13328 `Ca <- (Al<=0.8, K<=0.2, Mg<=0.2, Na<=0.4) [RHS<=2]` | #13271, #13768, #13992, #13993, #13994 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13272 `Ca <- (Ba<=0, K<=0.1, Mg<=0.2, Na<=1) [RHS<=2]` | #13915, #13999, #14000 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13277 `Ca <- (Ba<=0, K<=0.2, Mg<=1.2, Na<=0) [RHS<=2]` | #14043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13441 `Ca <- (ID<=9, K<=0.3, Mg<=1.2, Na<=1) [RHS<=2]` | #13278, #13280, #13281, #13288, #13290 | condizione ridondante × 5 |
| RHS=Ca, soglia 2 | #13432 `Ca <- (ID<=9, K<=1.2, Mg<=0, Na<=0.8) [RHS<=2]` | #13279 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13871 `Ca <- (ID<=10, K<=0.1, Na<=0.6, Si<=0.4) [RHS<=2]` | #13286 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13447 `Ca <- (ID<=9, K<=1.1, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13289 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13724 `Ca <- (Al<=0.7, ID<=1, Si<=0.4) [RHS<=2]` | #13293 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13295 `Ca <- (Ba<=1, ID<=12, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=2]` | #13740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13297 `Ca <- (Ba<=0, ID<=12, Mg<=1.2, Na<=1.2, Si<=1.1) [RHS<=2]` | #13300 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13545 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=2]` | #13299, #13557, #13699, #13749, #13807 | sbilanciata × 5 |
| RHS=Ca, soglia 2 | #13951 `Ca <- (Al<=0.8, ID<=5, Mg<=1.2, Si<=0.3) [RHS<=2]` | #13302 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13309 `Ca <- (Al<=0.2, K<=0, Si<=0.6, Type<=0) [RHS<=2]` | #14078 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13316 `Ca <- (Al<=0.6, K<=0, Mg<=0.4, Na<=0.6) [RHS<=2]` | #13329 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13322 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13324, #13334, #13634, #13757, #13758, #13760, #13761, #13762, #13772 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13323 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.3, Na<=0.6) [RHS<=2]` | #13759, #13766 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13352 `Ca <- (Al<=0.8, ID<=4, Na<=0.2, Si<=0.3) [RHS<=2]` | #14052 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13353 `Ca <- (Al<=0.5, ID<=9, Na<=0.1, Si<=0.3) [RHS<=2]` | #14053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13720 `Ca <- (Al<=0.7, ID<=2, Si<=0.2) [RHS<=2]` | #13355, #13874, #13959 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #14059 `Ca <- (Ba<=1, ID<=5, Na<=0.4, Si<=0.2) [RHS<=2]` | #13356, #13357 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13364 `Ca <- (Al<=0.8, ID<=1, Na<=0.4, Si<=1.1) [RHS<=2]` | #13886, #14058 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 2 | #13365 `Ca <- (Al<=0.5, ID<=9, Na<=0.3, Si<=0.2) [RHS<=2]` | #14060 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13794 `Ca <- (K<=1.2, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=2]` | #13372, #14027 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13514 `Ca <- (Al<=0.8, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=2]` | #13399, #13403, #13509 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13655 `Ca <- (Ba<=0, ID<=12, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=2]` | #13410 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13418 `Ca <- (Al<=0.2, Mg<=1.2, Na<=0) [RHS<=2]` | #14038 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13434 `Ca <- (ID<=2, K<=1.1, Mg<=1, Na<=0.8) [RHS<=2]` | #13440, #13873 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13443 `Ca <- (ID<=3, K<=0.6, Mg<=1.2, Na<=1) [RHS<=2]` | #13435, #13883 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13438 `Ca <- (ID<=7, K<=1.1, Mg<=1.2, Na<=0.4) [RHS<=2]` | #13714, #13813 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13802 `Ca <- (ID<=10, K<=0.1, Na<=0.1) [RHS<=2]` | #13439 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13444 `Ca <- (ID<=9, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13445 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13450 `Ca <- (ID<=12, K<=0.3, Si<=0) [RHS<=2]` | #13722, #13878, #14042 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13453 `Ca <- (Al<=0.7, Ba<=2, Mg<=0, Na<=0.6, Si<=0.3) [RHS<=2]` | #13486 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13526 `Ca <- (Al<=0.7, Ba<=1, Mg<=0.1, Si<=0) [RHS<=2]` | #13458, #13793, #14025 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14029 `Ca <- (Al<=0.2, Mg<=0.2, Na<=1, Si<=0.3) [RHS<=2]` | #13469, #13498, #14028 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13483 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.2, Na<=0.9, Si<=0.2) [RHS<=2]` | #13470, #13477, #13516 | sbilanciata × 3 |
| RHS=Ca, soglia 2 | #13510 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=1.2, Si<=1.2) [RHS<=2]` | #13842 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13532 `Ca <- (Ba<=1, Fe<=0, ID<=4, Si<=0.2, Type<=0) [RHS<=2]` | #14050 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13534 `Ca <- (Al<=0.8, Ba<=1, ID<=12, Mg<=0, Na<=1) [RHS<=2]` | #13681 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13537 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.3, Na<=1) [RHS<=2]` | #13554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13540 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.1, Na<=0.8) [RHS<=2]` | #13543, #13742 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13614 `Ca <- (Al<=0.4, ID<=2, K<=0.1, Na<=1.2) [RHS<=2]` | #13541 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13616 `Ca <- (Al<=0.4, ID<=3, K<=0.1, Na<=1) [RHS<=2]` | #13542 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13547 `Ca <- (Al<=0.7, Ba<=0, ID<=9, Mg<=0.8, Na<=0.7) [RHS<=2]` | #13553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13549 `Ca <- (Al<=0.7, Ba<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=2]` | #13550 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13551 `Ca <- (Al<=1.1, Ba<=0, ID<=9, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13751 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13651 `Ca <- (Ba<=0, ID<=7, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #13552, #13556 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13558 `Ca <- (Al<=1.1, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5) [RHS<=2]` | #13712, #13752 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13571 `Ca <- (Al<=0.4, K<=0.1, Na<=0.2, Si<=0) [RHS<=2]` | #13596, #13797, #13956, #14034, #14035 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13590 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Si<=1.1, Type<=2) [RHS<=2]` | #13597 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13592 `Ca <- (Al<=0.8, Ba<=1, K<=0, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=2]` | #13599 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13664 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=2) [RHS<=2]` | #13600, #13601, #13673 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13718 `Ca <- (Al<=0, ID<=4, Si<=1.2) [RHS<=2]` | #13608, #13965 | condizione ridondante × 2 |
| RHS=Ca, soglia 2 | #13725 `Ca <- (Al<=0.1, ID<=3, Si<=1.2) [RHS<=2]` | #13611 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13631 `Ca <- (Ba<=0, K<=0.2, Mg<=0.2, Na<=1, Type<=3) [RHS<=2]` | #13911, #13914, #13918, #13995, #14007 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13650 `Ca <- (Ba<=0, ID<=12, K<=0, Na<=1.2, Si<=0.8) [RHS<=2]` | #13654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13652 `Ca <- (Ba<=0, ID<=11, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=2]` | #13653, #13656 | sbilanciata × 2 |
| RHS=Ca, soglia 2 | #13678 `Ca <- (Al<=0.9, Ba<=1, Mg<=0, Si<=0.3, Type<=1) [RHS<=2]` | #14087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13698 `Ca <- (Al<=0.7, ID<=8, K<=0.5, Mg<=1.2, Na<=1) [RHS<=2]` | #13705 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13734 `Ca <- (K<=0.4, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=2]` | #13729, #13775, #13789 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13736 `Ca <- (K<=0.3, Mg<=0.3, Na<=0.5, Type<=0) [RHS<=2]` | #13906 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13905 `Ca <- (Al<=0, Mg<=1, Na<=1.2, Type<=0) [RHS<=2]` | #13764 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13952 `Ca <- (Al<=0.8, ID<=7, Mg<=1.2, Si<=0) [RHS<=2]` | #13805, #13806, #14014 | condizione ridondante × 3 |
| RHS=Ca, soglia 2 | #13841 `Ca <- (Al<=0.3, Ba<=2, Mg<=0.7, Na<=0.3, Si<=0.7, Type<=4) [RHS<=2]` | #13865 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13884 `Ca <- (ID<=6, K<=0.1, Na<=0.8, Si<=1) [RHS<=2]` | #13885 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #13990 `Ca <- (Al<=0.4, Ba<=1, K<=0, Mg<=0.4, Na<=0.9) [RHS<=2]` | #13912 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13991 `Ca <- (Al<=0.4, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=2]` | #13913 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #14008 `Ca <- (Al<=0.4, Ba<=1, K<=1.1, Mg<=0.2, Na<=0.7) [RHS<=2]` | #13926, #14010 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 2 | #13933 `Ca <- (Al<=0, Mg<=1.2, Si<=1, Type<=1) [RHS<=2]` | #14090 | condizione ridondante × 1 |
| RHS=Ca, soglia 2 | #13964 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Si<=1.1) [RHS<=2]` | #13966 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 2 | #14069 `Ca <- (Al<=0.3, K<=0.2, Mg<=1.2, Si<=0.3, Type<=2) [RHS<=2]` | #14085 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14099 `Ca <- (Al<=0.1, ID<=4, K<=0.1, Si<=0.9, Type<=0) [RHS<=1]` | #14375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15767 `Ca <- (Al<=0.2, ID<=10, K<=0, Si<=0.7) [RHS<=1]` | #14100, #14671, #14709 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15129 `Ca <- (K<=1.2, Mg<=0.2, Si<=0, Type<=0) [RHS<=1]` | #14101, #14164, #14381, #14382, #14383, #14455, #14658, #14678, #14707, #14785, #14837, #14861, #14862, #14865, #14869, #14870, #14871, #15007, #15008, #15009, #15010, #15130, #15131, #15156, #15294, #15374, #15502, #15659, #15708, #15710, #15711, #15744, #15745, #15746, #15760, #15764, #15832, #15833, #15834, #15856, #15857, #15874, #15887, #15888, #15898 | condizione ridondante × 29; a parità di distanza, si tiene la prima nell'ordine del file × 16 |
| RHS=Ca, soglia 1 | #15774 `Ca <- (Al<=0.1, ID<=10, K<=0, Si<=1.2) [RHS<=1]` | #14102, #14710 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15761 `Ca <- (Al<=0.3, ID<=10, K<=0, Si<=0.3) [RHS<=1]` | #14103, #14366 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14104 `Ca <- (Al<=0.3, ID<=12, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #14708 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15771 `Ca <- (Al<=0.2, ID<=3, K<=0.2, Si<=0.2) [RHS<=1]` | #14105, #14267, #14365, #14399, #15274, #15298 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15303 `Ca <- (Al<=0, ID<=9, Na<=0.5, Si<=0.2) [RHS<=1]` | #14106, #14107, #14270, #14400, #14401, #14402, #15275, #15276, #15280, #15281, #15282, #15516, #15519, #15759, #15776, #15783, #15784 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ca, soglia 1 | #14108 `Ca <- (Al<=0.4, ID<=5, Mg<=1, Na<=0.3, Si<=0.5) [RHS<=1]` | #14308 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14109 `Ca <- (Al<=0.2, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.5) [RHS<=1]` | #14309, #14628, #14635 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14110 `Ca <- (Al<=0.4, ID<=12, Mg<=0.7, Na<=0.3, Si<=0.4) [RHS<=1]` | #14225, #14310, #14314, #14503, #15677 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14112 `Ca <- (Al<=0.1, ID<=4, Mg<=1.2, Na<=0.4, Si<=0.9) [RHS<=1]` | #14125 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15239 `Ca <- (Ba<=1, ID<=2, Mg<=0.2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14114, #14500 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14179 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14115, #14243, #14247, #14614 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14116 `Ca <- (Al<=0.4, ID<=12, Mg<=0.9, Na<=0.4, Si<=0.2) [RHS<=1]` | #14501 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14117 `Ca <- (Al<=0.5, ID<=9, Mg<=0.2, Na<=0.3, Si<=0.4) [RHS<=1]` | #14645 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14136 `Ca <- (Al<=0.7, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.3) [RHS<=1]` | #14118, #14139, #14248, #14313, #14521, #14579, #14592, #14616, #15255, #15273, #15678 | condizione ridondante × 7; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14119 `Ca <- (Al<=0.5, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #14205, #14644 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14120 `Ca <- (Al<=0.8, ID<=12, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=1]` | #14137, #14245, #15191, #15250 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14145 `Ca <- (Al<=0.1, ID<=12, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #14121, #14122, #14260 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14524 `Ca <- (Al<=0, ID<=12, Mg<=0.6, Na<=0.5) [RHS<=1]` | #14123, #14126, #14528, #14529, #15302 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14124 `Ca <- (Al<=0.5, ID<=12, Mg<=1.2, Na<=0.1, Si<=0.5) [RHS<=1]` | #14315, #14625, #15252 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14665 `Ca <- (Al<=0.3, ID<=12, K<=1.2, Mg<=1, Si<=0.1) [RHS<=1]` | #14129, #14172, #14188, #14217, #14568, #14663, #14666, #14696 | sbilanciata × 4; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14130 `Ca <- (Al<=0.8, ID<=6, Mg<=0, Na<=0.3, Si<=0.4) [RHS<=1]` | #14141, #14643, #15234 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15151 `Ca <- (Al<=0.9, K<=0, Mg<=0, Si<=0.1) [RHS<=1]` | #14132, #14578, #14623, #15559, #15860 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14133 `Ca <- (Al<=0.8, ID<=3, Mg<=0.9, Na<=0.1, Si<=1.2) [RHS<=1]` | #15187, #15254 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #14532 `Ca <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.4) [RHS<=1]` | #14134, #15563, #15600 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14135 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.4, Si<=0.2) [RHS<=1]` | #15240, #15267 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14138 `Ca <- (Al<=0.8, ID<=8, Mg<=0.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14596, #15241, #15248 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14147 `Ca <- (Al<=0.8, ID<=7, Mg<=0.9, Na<=0.2, Si<=0.3) [RHS<=1]` | #14140, #15271 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14142 `Ca <- (Al<=0.8, ID<=7, Mg<=0.2, Na<=0.3, Si<=0.3) [RHS<=1]` | #15246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14143 `Ca <- (Al<=0.8, ID<=12, Mg<=0.7, Na<=0.2, Si<=0.1) [RHS<=1]` | #15190 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14146 `Ca <- (Al<=0.2, ID<=5, Mg<=1.2, Na<=0.5, Si<=0.1) [RHS<=1]` | #14319 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15185 `Ca <- (ID<=10, K<=1.2, Mg<=1, Na<=0.2, Si<=0.3) [RHS<=1]` | #14149, #14150, #15173, #15186 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14152 `Ca <- (Al<=0, Ba<=1, Mg<=0.4, Na<=0.3) [RHS<=1]` | #15868 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14153 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=1]` | #15377, #15706, #15816 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14154 `Ca <- (Al<=0.1, Ba<=0, Mg<=1.2, Na<=0) [RHS<=1]` | #14236, #14288, #14307, #14604, #15147, #15287, #15296, #15492, #15580, #15681 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 1 | #14155 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.4, Na<=0.1) [RHS<=1]` | #15814 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14156 `Ca <- (Al<=0, Ba<=0, Mg<=0.7, Na<=0.1) [RHS<=1]` | #15135 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14157 `Ca <- (Ba<=1, ID<=1, Mg<=0, Si<=0.2) [RHS<=1]` | #14703 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14701 `Ca <- (Al<=0.2, ID<=10, K<=1.2, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14165, #14702 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14166 `Ca <- (Al<=0.3, Ba<=0, ID<=12, Mg<=0.7, Si<=0.3) [RHS<=1]` | #14231, #14259 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14167 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14674 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14168, #14311 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14661 `Ca <- (Al<=0.1, ID<=10, K<=1.2, Mg<=0.9, Si<=1) [RHS<=1]` | #14169, #14170, #14171, #14174, #14657, #14659, #14660, #14662 | sbilanciata × 8 |
| RHS=Ca, soglia 1 | #14173 `Ca <- (Al<=0.4, Ba<=0, ID<=12, Mg<=0.4, Si<=0.1) [RHS<=1]` | #14664 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14175 `Ca <- (Al<=0.1, Ba<=0, ID<=12, Mg<=0.4, Si<=1.2) [RHS<=1]` | #15607 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14177 `Ca <- (Al<=0.1, Ba<=0, ID<=7, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14178 `Ca <- (Al<=0, Ba<=0, ID<=9, Mg<=0.9, Si<=1.2) [RHS<=1]` | #14215, #14557, #14676, #15425, #15544 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14181 `Ca <- (Al<=0.6, Ba<=0, ID<=12, Mg<=0, Si<=0.1) [RHS<=1]` | #14246, #15679, #15683, #15715, #15717, #15727, #15731, #15735 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14182 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=1, Si<=0.4) [RHS<=1]` | #15757 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15518 `Ca <- (Al<=0.5, Ba<=0, ID<=1, Si<=0.9) [RHS<=1]` | #14183, #14190, #14409, #14411, #15253, #15270, #15428, #15754, #15755, #15782, #15787 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14184 `Ca <- (Al<=0.7, Ba<=0, ID<=4, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14185, #14241, #14244, #15265 | condizione ridondante × 2; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14186 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.1, Si<=0.3) [RHS<=1]` | #14240, #14242, #14249 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14187 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Si<=0.3) [RHS<=1]` | #14700 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15332 `Ca <- (ID<=7, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14191, #14554, #14647, #15180, #15545, #15551, #15552 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #14193 `Ca <- (ID<=4, K<=0.5, Mg<=0, Na<=1, Type<=0) [RHS<=1]` | #14298 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14194 `Ca <- (ID<=12, K<=0.3, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15547 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15339 `Ca <- (ID<=4, K<=0.2, Mg<=0.4, Na<=1) [RHS<=1]` | #14195, #15347 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15341 `Ca <- (ID<=2, K<=0.3, Mg<=0.3, Na<=1.2) [RHS<=1]` | #14196, #14197, #15028, #15182, #15199, #15340, #15342, #15664 | condizione ridondante × 5; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14198 `Ca <- (ID<=5, K<=1.2, Mg<=0, Na<=0.2, Type<=0) [RHS<=1]` | #14302 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15344 `Ca <- (ID<=3, K<=0.4, Mg<=0.2, Na<=1) [RHS<=1]` | #14199, #15188, #15189 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14534 `Ca <- (Al<=0.6, ID<=3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #14200, #15345, #15601 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14202 `Ca <- (ID<=12, K<=0, Mg<=0.4, Na<=0.6, Type<=0) [RHS<=1]` | #14203, #14281, #15614 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15788 `Ca <- (Al<=0.7, ID<=1, K<=1.2, Si<=0.4) [RHS<=1]` | #14204, #14410, #15166, #15168, #15171, #15321, #15322, #15848 | condizione ridondante × 8 |
| RHS=Ca, soglia 1 | #14208 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #15329, #15722 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14210 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.9, Na<=1.2, Si<=1.1) [RHS<=1]` | #14211, #14213, #14214, #14216 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14212 `Ca <- (Al<=0.2, Ba<=0, ID<=7, Mg<=0.9, Na<=1, Si<=1.2) [RHS<=1]` | #14563 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14224 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=1, Na<=0.2, Si<=0.7) [RHS<=1]` | #14218, #14498, #14559, #14585, #14624 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #15256 `Ca <- (Ba<=0, ID<=2, Mg<=0.2, Na<=1.2, Si<=1.2) [RHS<=1]` | #14222, #15431, #15432 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15257 `Ca <- (Ba<=0, ID<=3, Mg<=0.2, Na<=1.2, Si<=1) [RHS<=1]` | #14223, #14238, #14606, #15558 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15192 `Ca <- (ID<=8, K<=0.4, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14226, #14250, #14514, #14583, #14593, #14598, #14622, #14640, #15204 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15258 `Ca <- (Ba<=0, ID<=4, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14227, #14235 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15259 `Ca <- (Ba<=0, ID<=6, Mg<=1.2, Na<=0.1, Si<=0.7) [RHS<=1]` | #14228, #15233 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15436 `Ca <- (Al<=0.4, Ba<=0, ID<=2, Mg<=0.4, Na<=0.5) [RHS<=1]` | #14229, #15501 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14230 `Ca <- (Al<=0.5, Ba<=0, ID<=12, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14239 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15263 `Ca <- (Ba<=0, ID<=6, Mg<=0.1, Na<=1.1, Si<=0.5) [RHS<=1]` | #14232, #14234, #14258, #15261 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15262 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.2, Si<=0.6) [RHS<=1]` | #14233, #15223, #15269 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14252 `Ca <- (Al<=0.3, Ba<=0, ID<=7, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #14515, #15736 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14253 `Ca <- (Al<=0.2, Ba<=0, ID<=8, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15688 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14254, #15691 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14509 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=1.2, Si<=0.8, Type<=0) [RHS<=1]` | #14255, #14633, #15750 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14256 `Ca <- (Al<=0.3, Ba<=0, ID<=5, Mg<=0.9, Na<=1.2, Si<=1.1) [RHS<=1]` | #14634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14379 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=0.7, Si<=0.9) [RHS<=1]` | #14257, #14374, #14558, #14637, #15230 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14739 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #14262, #14738, #14888, #15463 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14264 `Ca <- (Al<=0.2, Ba<=0, K<=0, Na<=0.1, Si<=0.6, Type<=3) [RHS<=1]` | #14266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15297 `Ca <- (Al<=0.2, ID<=2, Na<=0.5, Si<=0.2) [RHS<=1]` | #14269, #14397, #15520, #15781 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14271 `Ca <- (Al<=0.7, Ba<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=1]` | #14408 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14272 `Ca <- (Ba<=1, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=1]` | #14527, #15338, #15666 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #14275 `Ca <- (Ba<=1, ID<=2, Mg<=0.4, Na<=0.2) [RHS<=1]` | #15350 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14276 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.1) [RHS<=1]` | #14531, #15343, #15434 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14299 `Ca <- (ID<=5, K<=0.8, Mg<=0.9, Na<=1.2, Si<=1.1, Type<=0) [RHS<=1]` | #14277, #14295, #15163, #15330 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14508 `Ca <- (Ba<=0, ID<=6, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14278, #15749 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15217 `Ca <- (ID<=6, K<=0.2, Mg<=1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14279, #14280, #14294, #15218, #15325 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14620 `Ca <- (Al<=1.2, ID<=10, K<=0.2, Mg<=1, Na<=1.1, Si<=0.4) [RHS<=1]` | #14282, #14284 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14283 `Ca <- (ID<=12, K<=0.5, Mg<=1, Na<=1.1, Si<=0.4, Type<=0) [RHS<=1]` | #14285, #14293, #15719, #15720 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14639 `Ca <- (Al<=0.6, ID<=12, K<=0.3, Mg<=0.9, Na<=0.2, Si<=1.2) [RHS<=1]` | #14286, #14287, #14292, #14300, #14586, #14627, #14641, #15674, #15693 | sbilanciata × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15197 `Ca <- (ID<=9, K<=0.3, Mg<=1, Na<=0.2, Si<=0.9) [RHS<=1]` | #14289, #14301, #15177 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15178 `Ca <- (ID<=7, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #14291, #14570, #14619, #14621, #15328 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15175 `Ca <- (ID<=3, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14297, #14517 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14303 `Ca <- (ID<=12, K<=0.2, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14304, #14305 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14316 `Ca <- (Al<=0.8, ID<=8, Mg<=1, Na<=0.4, Si<=0.2, Type<=0) [RHS<=1]` | #14317 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15777 `Ca <- (Al<=0.3, ID<=10, K<=0.1, Si<=0.1) [RHS<=1]` | #14318, #15202, #15215 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14320 `Ca <- (Al<=0.1, K<=1.2, Na<=0, Type<=0) [RHS<=1]` | #14364, #14493, #14496, #14512, #14584, #14594, #15136, #15272, #15448, #15513, #15588, #15818 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 1 | #14323 `Ca <- (ID<=8, K<=1.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14679 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15331 `Ca <- (ID<=8, K<=0.1, Si<=0) [RHS<=1]` | #14325, #14326, #15569, #15658 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14327 `Ca <- (ID<=2, K<=0, Mg<=0, Si<=1.1) [RHS<=1]` | #14688 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14328 `Ca <- (ID<=3, K<=0.4, Mg<=0, Si<=0.3) [RHS<=1]` | #14692, #15697 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14329 `Ca <- (ID<=1, K<=0.4, Mg<=0, Si<=1.1) [RHS<=1]` | #15349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14330 `Ca <- (ID<=2, K<=0.4, Mg<=0, Si<=0.4) [RHS<=1]` | #14697 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15148 `Ca <- (Al<=0, K<=0.4, Mg<=1.2, Si<=0.5) [RHS<=1]` | #14334, #14358, #14766, #14774, #14775, #14777, #14895, #14919, #14980, #14985, #15033, #15060, #15061, #15372, #15382, #15475, #15635 | condizione ridondante × 17 |
| RHS=Ca, soglia 1 | #15150 `Ca <- (Al<=1, K<=0.3, Mg<=0.2, Si<=0) [RHS<=1]` | #14336, #14341, #14350, #14355, #14359, #14746, #14747, #14748, #14765, #14767, #14773, #14797, #14827, #14833, #14841, #14846, #14863, #14872, #15160, #15161, #15362, #15364, #15375, #15466, #15467, #15533, #15589, #15592, #15709, #15831, #15843, #15859, #15863, #15876, #15893, #15901 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=Ca, soglia 1 | #14338 `Ca <- (Al<=1.2, Ba<=0, K<=0.2, Mg<=0, Si<=0.2) [RHS<=1]` | #15406 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14735 `Ca <- (Al<=1.2, K<=0, Mg<=1.2, Na<=0.7, Si<=0.2) [RHS<=1]` | #14339, #14412, #14743, #14892, #14893, #15465 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14343 `Ca <- (Al<=0, Ba<=1, K<=1, Mg<=0.4, Si<=0.7) [RHS<=1]` | #15471 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15359 `Ca <- (Al<=0, Ba<=0, Mg<=0.4, Si<=1) [RHS<=1]` | #14344, #14346, #14363, #15472, #15800 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15354 `Ca <- (Al<=0, Ba<=0, Mg<=1.1, Si<=0.4) [RHS<=1]` | #14345, #14361, #14776, #14786, #15062, #15487, #15488, #15527, #15866 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #15360 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.1, Si<=0.7) [RHS<=1]` | #14347 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14348 `Ca <- (Al<=0.1, Ba<=1, K<=0.1, Mg<=0.9, Si<=0.6) [RHS<=1]` | #14899, #14900, #15385, #15469, #15478, #15645 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14349 `Ca <- (Al<=0.1, Ba<=1, K<=0, Mg<=0.3, Si<=1.2) [RHS<=1]` | #15794 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14351 `Ca <- (Al<=0.4, Ba<=1, K<=0.3, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14794 `Ca <- (Al<=0.3, K<=0.3, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #14352, #14443 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14353 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14758, #14906 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14760 `Ca <- (Al<=0.6, K<=0.1, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #14354, #14442, #14907, #15040 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14356 `Ca <- (Al<=0, Ba<=1, K<=0.4, Mg<=0.5, Si<=1.2) [RHS<=1]` | #15379 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15155 `Ca <- (Al<=0.4, K<=0.3, Mg<=0.7, Si<=0.1) [RHS<=1]` | #14360, #14790, #14832, #15117, #15118, #15119, #15358, #15381, #15402 | condizione ridondante × 8; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14367 `Ca <- (Al<=0.3, ID<=12, K<=0, Na<=0.5, Si<=0.3) [RHS<=1]` | #14553 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15762 `Ca <- (Al<=0.3, ID<=12, K<=0, Si<=0.2) [RHS<=1]` | #14368, #14642, #14656 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14369 `Ca <- (Al<=0.3, ID<=7, K<=0, Na<=1.2, Si<=0.7) [RHS<=1]` | #14406, #15229 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14370 `Ca <- (Al<=0.3, ID<=12, K<=0, Na<=0.2, Si<=1.2) [RHS<=1]` | #14488 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14371 `Ca <- (Al<=0.2, ID<=12, K<=0, Na<=0.3, Si<=1.2) [RHS<=1]` | #14711, #15231 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15517 `Ca <- (Al<=0, Ba<=0, ID<=4, Si<=0.9) [RHS<=1]` | #14376, #14569, #15427, #15553, #15765 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14377 `Ca <- (Al<=0.2, ID<=4, K<=0.1, Na<=1.2, Si<=0.6) [RHS<=1]` | #14407 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15773 `Ca <- (Al<=0.2, ID<=6, K<=0, Si<=0.9) [RHS<=1]` | #14378, #15550 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14380 `Ca <- (Al<=0.3, ID<=3, K<=0.1, Na<=1.2, Si<=0.5) [RHS<=1]` | #15561 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14386 `Ca <- (Al<=0.2, ID<=11, K<=0, Na<=0.4, Si<=0.7) [RHS<=1]` | #14384, #14394 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14385 `Ca <- (Al<=0.1, ID<=11, K<=0, Na<=0.4, Si<=1.2) [RHS<=1]` | #15687 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14388 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #15277 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14389 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Na<=0.1, Si<=0.9) [RHS<=1]` | #14505 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15778 `Ca <- (Al<=0.3, ID<=4, K<=0.1, Si<=0.3) [RHS<=1]` | #14392, #15785 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15758 `Ca <- (Al<=0.1, ID<=3, K<=1.2, Si<=0.9) [RHS<=1]` | #14398, #15515 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15314 `Ca <- (Al<=0.2, ID<=2, Na<=0.2, Si<=0.5) [RHS<=1]` | #14403 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15295 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.7) [RHS<=1]` | #14405 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14983 `Ca <- (Al<=0.2, Ba<=0, K<=0.3, Mg<=0.9, Na<=0.3, Si<=0.9) [RHS<=1]` | #14413 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15384 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.7, Si<=0.6) [RHS<=1]` | #14414, #14959, #15618 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14974 `Ca <- (Al<=1.2, Ba<=0, K<=0, Mg<=1.2, Na<=0.4, Si<=0.6) [RHS<=1]` | #14415 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14972 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.9, Na<=0.9, Si<=0.6) [RHS<=1]` | #14416, #14915, #14924, #14958 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14925 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14417, #14441, #14905, #14970 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14835 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #14418, #14912 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14795 `Ca <- (Al<=0.7, K<=0.2, Mg<=0.8, Na<=0.5, Si<=0.3) [RHS<=1]` | #14419, #15479 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14420 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.1, Na<=0.5, Si<=1.2, Type<=1) [RHS<=1]` | #14421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14423 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0.6, Na<=0.7, Si<=0.9, Type<=1) [RHS<=1]` | #14422, #14435 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14949 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.1, Si<=0.9) [RHS<=1]` | #14424, #14425, #14945, #14968 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14901 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.7) [RHS<=1]` | #14426 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14956 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.5) [RHS<=1]` | #14427, #14428, #14429 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14436 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.7, Na<=1.2, Si<=1.1, Type<=1) [RHS<=1]` | #14440 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15809 `Ca <- (Al<=0.1, Ba<=1, K<=0.4, Mg<=0.3, Na<=0.5) [RHS<=1]` | #14437, #15622 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15378 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.3, Na<=1.2, Si<=1.2) [RHS<=1]` | #14438, #14439, #15380, #15705 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15162 `Ca <- (Al<=0.2, K<=0.4, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14444, #14736, #14750, #14753, #14847, #14848, #14991, #15032, #15114, #15123, #15125, #15152, #15861 | condizione ridondante × 12; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14782 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14445, #14446, #14982, #14986, #15066, #15390, #15490 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15373 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.7) [RHS<=1]` | #14447, #14910, #14967, #14988, #14990, #15376, #15481, #15486 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14856 `Ca <- (Al<=0.8, Mg<=1, Na<=0.5, Si<=0.1, Type<=0) [RHS<=1]` | #14450, #14878 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14451 `Ca <- (Ba<=0, Mg<=1, Na<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14453, #15538, #15633, #15648, #15649 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14452 `Ca <- (Ba<=1, Mg<=1, Na<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #14882 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14454 `Ca <- (Ba<=1, Mg<=1.2, Na<=0.1, Si<=0.3, Type<=0) [RHS<=1]` | #14876, #15024 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14457 `Ca <- (Ba<=1, Mg<=1.2, Na<=0, Si<=0.4, Type<=0) [RHS<=1]` | #14879, #14880, #15015, #15016, #15085, #15090 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15441 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.1) [RHS<=1]` | #14459 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14462 `Ca <- (Ba<=0, K<=0.3, Mg<=1.2, Na<=0, Si<=0.6) [RHS<=1]` | #14734, #14916, #14943, #15704 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14463 `Ca <- (Ba<=0, K<=0.3, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=1]` | #14468, #15410 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15593 `Ca <- (K<=1.2, Mg<=0, Na<=0.3, Si<=0) [RHS<=1]` | #14469, #14484, #14485, #14538, #14670, #14731, #15829 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15139 `Ca <- (Al<=0.4, Na<=0, Si<=0.2, Type<=1) [RHS<=1]` | #14471, #14784, #15144, #15145, #15449, #15497, #15838 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14475 `Ca <- (Al<=0.3, K<=0, Na<=0.5, Si<=0.3, Type<=1) [RHS<=1]` | #14490 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14477 `Ca <- (Al<=0.3, K<=0, Na<=0.2, Si<=0.5, Type<=2) [RHS<=1]` | #14769, #15803 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14478 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.5, Type<=2) [RHS<=1]` | #14482 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15447 `Ca <- (Al<=0.3, K<=0, Na<=0.1, Si<=0.2) [RHS<=1]` | #14480, #15097, #15590, #15844 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15153 `Ca <- (Al<=0.7, K<=0, Mg<=0.8, Si<=0.1) [RHS<=1]` | #14483, #14737, #14745, #14828, #15862 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #15137 `Ca <- (Al<=0.1, Na<=0.2, Si<=0, Type<=2) [RHS<=1]` | #14486, #15289, #15445 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15290 `Ca <- (Al<=0, K<=0.1, Si<=0.2, Type<=2) [RHS<=1]` | #14494 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15141 `Ca <- (Al<=0.1, Na<=0.1, Si<=0.1, Type<=1) [RHS<=1]` | #14495 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15242 `Ca <- (Ba<=1, ID<=3, Mg<=0.2, Na<=0.4, Si<=0.3) [RHS<=1]` | #14502 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14507 `Ca <- (Ba<=0, ID<=5, Mg<=1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14511, #14516, #15748 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14510 `Ca <- (Ba<=0, ID<=10, Mg<=1, Na<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #14609, #14613, #15511 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15752 `Ca <- (Ba<=0, ID<=12, Mg<=0.2, Si<=0.3, Type<=0) [RHS<=1]` | #14513, #15714, #15741 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15509 `Ca <- (Al<=0.6, Ba<=0, ID<=12, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14519, #15512 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14535 `Ca <- (Al<=0.5, ID<=3, Mg<=0.2, Na<=0.4) [RHS<=1]` | #14525, #15435, #15437, #15500, #15564, #15565, #15599 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15566 `Ca <- (Al<=0, ID<=1, Si<=0.9) [RHS<=1]` | #14526, #15743 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14533 `Ca <- (Al<=0.8, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=1]` | #15309, #15438, #15669, #15853 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15505 `Ca <- (ID<=1, K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #14537, #14539, #14669, #14706, #14722, #14723, #14724, #15222, #15334, #15348, #15562, #15576, #15663, #15772, #15910, #15911, #15912, #15913 | condizione ridondante × 14; sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15506 `Ca <- (ID<=2, K<=0.1, Si<=0.4, Type<=0) [RHS<=1]` | #14540, #14726, #15915 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14541 `Ca <- (ID<=11, K<=0.5, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #14544 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14545 `Ca <- (ID<=12, K<=1.2, Mg<=0.2, Si<=0.2, Type<=0) [RHS<=1]` | #14542, #14677 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14543 `Ca <- (ID<=12, K<=0.4, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #14716, #14719, #14720, #15611, #15612 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14694 `Ca <- (Al<=0.5, ID<=5, K<=0.1, Mg<=1.2, Si<=0.3) [RHS<=1]` | #14546, #15909 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14547 `Ca <- (ID<=7, K<=1.2, Mg<=0.6, Si<=0.2, Type<=0) [RHS<=1]` | #15213 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15179 `Ca <- (ID<=7, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14548, #15203 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14549 `Ca <- (ID<=5, K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15769 `Ca <- (Al<=0.3, ID<=3, K<=0, Si<=0.6) [RHS<=1]` | #14551 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14552 `Ca <- (Al<=0.5, ID<=12, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14582, #14607 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14655 `Ca <- (Al<=0.7, ID<=10, K<=0, Mg<=1.2, Si<=0.4) [RHS<=1]` | #14555, #14556 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14560 `Ca <- (Al<=0.3, ID<=12, K<=0.1, Mg<=1.1, Na<=0.5, Si<=0.5) [RHS<=1]` | #14580 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14561 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #15606 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14673 `Ca <- (Al<=0.5, ID<=12, K<=0.1, Mg<=1.2, Si<=0.2) [RHS<=1]` | #14562, #14682 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14567 `Ca <- (Al<=0.2, ID<=10, K<=0.5, Mg<=0.9, Na<=0.8, Si<=1.2) [RHS<=1]` | #14564, #14565, #14566, #14648 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14574 `Ca <- (Al<=0.6, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.8) [RHS<=1]` | #14571, #14575, #14617 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14573 `Ca <- (Al<=0.3, ID<=10, K<=0.2, Mg<=1, Na<=0.6, Si<=0.9) [RHS<=1]` | #15726 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15183 `Ca <- (ID<=6, K<=1.2, Mg<=0, Na<=1.2, Si<=0.6) [RHS<=1]` | #14576 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14581 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=1, Na<=0.4, Si<=0.5) [RHS<=1]` | #14629 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14587 `Ca <- (Al<=1.2, ID<=12, K<=0.3, Mg<=0, Na<=0.3, Si<=0.6) [RHS<=1]` | #14636 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15200 `Ca <- (ID<=7, K<=0.3, Mg<=1, Na<=0.4, Si<=0.9) [RHS<=1]` | #14588 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15195 `Ca <- (ID<=4, K<=1.1, Mg<=0.1, Na<=1.2, Si<=0.8) [RHS<=1]` | #14589, #14602 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15196 `Ca <- (ID<=8, K<=0.4, Mg<=1.2, Na<=0.1, Si<=0.8) [RHS<=1]` | #14590, #15194 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14595 `Ca <- (Al<=0.7, ID<=12, K<=0.4, Mg<=0, Na<=0.2, Si<=0.5) [RHS<=1]` | #15682 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15205 `Ca <- (ID<=5, K<=1.1, Mg<=0.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #14597, #14599, #15206, #15225 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15201 `Ca <- (ID<=7, K<=0.3, Mg<=0.2, Na<=1.1, Si<=0.4) [RHS<=1]` | #14600 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15211 `Ca <- (ID<=7, K<=0.4, Mg<=0.1, Na<=1.1, Si<=0.4) [RHS<=1]` | #14608 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14610 `Ca <- (Al<=0.5, ID<=10, K<=0.3, Mg<=0.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #14615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14684 `Ca <- (Al<=0.7, ID<=4, K<=1.2, Mg<=0.2, Si<=0.3) [RHS<=1]` | #14611, #15212 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15181 `Ca <- (ID<=7, K<=0.3, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14618 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14626 `Ca <- (Al<=0.3, ID<=8, K<=0.3, Mg<=1, Na<=1.2, Si<=0.9) [RHS<=1]` | #15327 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14630 `Ca <- (Al<=0.3, ID<=7, K<=1.2, Mg<=1, Na<=1.2, Si<=0.5) [RHS<=1]` | #14632 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14681 `Ca <- (Al<=0.3, ID<=12, K<=1.2, Mg<=0.7, Si<=0.2) [RHS<=1]` | #14646 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14654 `Ca <- (Al<=0.7, ID<=8, K<=0, Mg<=1.2, Si<=0.6) [RHS<=1]` | #14672, #14695 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14667 `Ca <- (Al<=0, ID<=12, K<=1.2, Mg<=0.4, Si<=1.2) [RHS<=1]` | #15546 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15780 `Ca <- (Al<=0.8, ID<=2, K<=0.1, Si<=0.2) [RHS<=1]` | #14680 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14683 `Ca <- (Al<=0.8, ID<=10, K<=0.3, Mg<=0, Si<=0.3) [RHS<=1]` | #15608 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14685 `Ca <- (Al<=0.8, ID<=4, K<=1.2, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14693 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14689 `Ca <- (Al<=0.5, ID<=10, K<=1.2, Mg<=0.1, Si<=0.3) [RHS<=1]` | #15224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15753 `Ca <- (Ba<=0, ID<=10, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #14690, #15510 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15779 `Ca <- (Al<=0.7, ID<=2, K<=0.1, Si<=0.4) [RHS<=1]` | #14698, #14699, #14725 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15574 `Ca <- (Ba<=0, ID<=8, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #14712, #15613 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14715 `Ca <- (Al<=0.1, ID<=12, K<=1.2, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #14713, #15508, #15605 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14721 `Ca <- (Al<=0.1, ID<=12, K<=0.5, Mg<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #14714, #15507, #15610 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #14717 `Ca <- (Al<=1, ID<=11, K<=0.5, Mg<=0.6, Si<=0.3, Type<=0) [RHS<=1]` | #14718, #15907, #15908 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14727 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.6, Na<=0, Si<=0.6) [RHS<=1]` | #14821, #15084 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14728 `Ca <- (Al<=0.3, K<=1.2, Mg<=0.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #14793 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14843 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #14729, #14840, #14845, #15418, #15421, #15655 | sbilanciata × 5; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14730 `Ca <- (Al<=0.2, K<=1.2, Mg<=0.2, Na<=1, Si<=0.2) [RHS<=1]` | #14788, #15865 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14740 `Ca <- (Al<=0.5, K<=0, Mg<=1.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15699, #15701 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14741 `Ca <- (Al<=0.1, K<=0.3, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14781, #14976, #15031, #15065 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15514 `Ca <- (K<=0, Si<=0, Type<=0) [RHS<=1]` | #14749, #14825, #15154, #15158, #15442, #15455, #15712, #15864, #15892 | condizione ridondante × 9 |
| RHS=Ca, soglia 1 | #15841 `Ca <- (Al<=0.4, Mg<=1, Na<=0.1, Si<=0.3) [RHS<=1]` | #14751, #14868, #14874, #14885 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14770 `Ca <- (Al<=0.4, K<=1, Mg<=1, Na<=0.6, Si<=0.1) [RHS<=1]` | #14752, #14771, #14772, #14826, #15656, #15657, #15895 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14783 `Ca <- (Al<=0.2, K<=0.5, Mg<=1, Na<=0.5, Si<=0.4) [RHS<=1]` | #14754, #14780, #14913, #14920, #15064, #15067, #15470, #15636 | condizione ridondante × 6; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14756 `Ca <- (Al<=0.6, K<=0.3, Mg<=0.1, Na<=0.7, Si<=0.2) [RHS<=1]` | #14755, #14811, #14987, #15039 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14757 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.8, Si<=0.1) [RHS<=1]` | #14904 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14759 `Ca <- (Al<=0.7, K<=0.1, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #14830 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14815 `Ca <- (Al<=0.5, K<=0.1, Mg<=1.2, Na<=1.2, Si<=0.1) [RHS<=1]` | #14761, #15891, #15900, #15905 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #14762 `Ca <- (Al<=0.7, K<=0.2, Mg<=1, Na<=0.3, Si<=0.3) [RHS<=1]` | #14911 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14763 `Ca <- (Al<=0.6, K<=0.2, Mg<=0.8, Na<=0.7, Si<=0.2) [RHS<=1]` | #15038 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15896 `Ca <- (Al<=0.4, K<=0.3, Mg<=1, Si<=0.1, Type<=2) [RHS<=1]` | #14764, #15075 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14779 `Ca <- (Al<=0.2, K<=1, Mg<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #15063, #15386 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #14787 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.2, Si<=0.2) [RHS<=1]` | #15403, #15643 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15822 `Ca <- (Al<=0.1, Mg<=1, Na<=0.5, Si<=0.2) [RHS<=1]` | #14789, #14853 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15821 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.5) [RHS<=1]` | #14791, #14839, #14979, #15367, #15653 | condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14796 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #14946 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14798 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.1) [RHS<=1]` | #14834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14800 `Ca <- (Al<=0.7, K<=0.3, Mg<=0.1, Na<=0.5, Si<=0.3) [RHS<=1]` | #14902, #14903 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14806 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.2, Si<=0.2) [RHS<=1]` | #14801, #15405 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15149 `Ca <- (Al<=0.7, K<=0.2, Mg<=0, Si<=0.1) [RHS<=1]` | #14803, #14807, #14814, #15370 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #14804 `Ca <- (Al<=0.3, K<=1, Mg<=1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15074, #15401, #15642 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15357 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.2) [RHS<=1]` | #14805 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15307 `Ca <- (Al<=0.5, ID<=12, Na<=0.1, Si<=0) [RHS<=1]` | #14808, #14838, #14875, #14883, #15278, #15591, #15667, #15789, #15830, #15846, #15847 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=Ca, soglia 1 | #14813 `Ca <- (Al<=0.6, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=1]` | #14809, #15408 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14810 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.2, Na<=0.3, Si<=0.2) [RHS<=1]` | #15404 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14812 `Ca <- (Al<=0.6, K<=1.2, Mg<=0, Na<=0.6, Si<=0.1) [RHS<=1]` | #14831 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15398 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.2, Si<=0.5) [RHS<=1]` | #14816, #14842, #15399, #15640 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14817 `Ca <- (Al<=0.2, K<=1, Mg<=0.9, Na<=0.4, Si<=0.5) [RHS<=1]` | #15632 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15285 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.6, Na<=0) [RHS<=1]` | #14820, #14822, #15083 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14823 `Ca <- (Al<=0.5, K<=1.2, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=1]` | #15411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15159 `Ca <- (Al<=0.2, K<=0, Mg<=1.2, Si<=0.1) [RHS<=1]` | #14829, #15444 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14844 `Ca <- (Al<=0.4, K<=1.2, Mg<=0.1, Na<=1.2, Si<=0.1) [RHS<=1]` | #15894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15397 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.1, Si<=0.6) [RHS<=1]` | #14851, #14866, #14937, #15639 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14852 `Ca <- (Al<=0, Mg<=1.2, Na<=0.5, Si<=0.9, Type<=0) [RHS<=1]` | #14857 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14867 `Ca <- (Al<=0.1, Mg<=1.2, Na<=0.4, Si<=0.5, Type<=3) [RHS<=1]` | #14884 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15828 `Ca <- (Al<=0.7, Mg<=0, Na<=0.1, Si<=0.3) [RHS<=1]` | #14877 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14887 `Ca <- (Al<=0.5, Ba<=1, K<=0, Mg<=1.2, Na<=0.7, Si<=0.4) [RHS<=1]` | #14890 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14889 `Ca <- (Al<=0.9, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.4) [RHS<=1]` | #14894 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15464 `Ca <- (Al<=0.7, Ba<=0, K<=0, Mg<=1.2, Si<=0.6, Type<=2) [RHS<=1]` | #14891, #15491 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15416 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.5, Na<=1.2, Si<=0.7) [RHS<=1]` | #14896, #14965, #14975 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14897 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=1.2, Na<=1.2, Si<=0.9) [RHS<=1]` | #14935, #15477 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15393 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.9, Na<=0.3, Si<=0.8) [RHS<=1]` | #14898, #14921 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #14908 `Ca <- (Al<=0.9, Ba<=0, K<=0.1, Mg<=1.2, Na<=1.1, Si<=0.1) [RHS<=1]` | #14914, #14927 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14909 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=1.2, Si<=1.2) [RHS<=1]` | #14923, #14934, #14936, #14944, #14951, #14961 | sbilanciata × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15482 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.7, Si<=1.1, Type<=2) [RHS<=1]` | #14918, #15476 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14922 `Ca <- (Al<=1.2, Ba<=0, K<=0.1, Mg<=0.1, Na<=0.6, Si<=0.6) [RHS<=1]` | #14930 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15363 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.1, Si<=0.2) [RHS<=1]` | #14928 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14929 `Ca <- (Al<=1.2, Ba<=0, K<=0.2, Mg<=0.8, Na<=0.4, Si<=0.4) [RHS<=1]` | #14973 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14931 `Ca <- (Al<=0.8, Ba<=0, K<=0.2, Mg<=0.7, Na<=0.9, Si<=0.4) [RHS<=1]` | #14932, #14942 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15396 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Na<=0.2, Si<=0.7) [RHS<=1]` | #14938 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15366 `Ca <- (Al<=0.2, Ba<=0, Mg<=0.7, Na<=1.2, Si<=0.6) [RHS<=1]` | #14939 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #14962 `Ca <- (Al<=0.4, Ba<=0, K<=0.2, Mg<=0.7, Na<=1.2, Si<=0.5) [RHS<=1]` | #14941, #14960 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14947 `Ca <- (Al<=0.4, Ba<=0, K<=0.3, Mg<=0.1, Na<=1.2, Si<=0.3) [RHS<=1]` | #15484 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14953 `Ca <- (Al<=0.5, Ba<=0, K<=0.2, Mg<=0.9, Na<=0.2, Si<=0.8) [RHS<=1]` | #14950, #14952 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #14955 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.7, Na<=0.2, Si<=1.1) [RHS<=1]` | #14964 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #14957 `Ca <- (Al<=0.6, Ba<=0, K<=0.2, Mg<=0, Na<=1.2, Si<=0.4) [RHS<=1]` | #14978 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15317 `Ca <- (Ba<=0, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=1]` | #14963, #15407 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15793 `Ca <- (Al<=0.2, Ba<=1, K<=0, Mg<=0.4, Na<=0.4) [RHS<=1]` | #14966 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15526 `Ca <- (Al<=0.3, Ba<=0, Mg<=0.2, Si<=0.3, Type<=3) [RHS<=1]` | #14981, #15409 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15489 `Ca <- (Al<=0.2, Ba<=0, K<=0.1, Mg<=0.9, Si<=0.4, Type<=3) [RHS<=1]` | #14984, #15468 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15361 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.2, Si<=0.6) [RHS<=1]` | #14989, #15532, #15811 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15170 `Ca <- (Al<=0.8, Fe<=0, ID<=1, Si<=0.2) [RHS<=1]` | #14992, #15422, #15849 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #14993 `Ca <- (Ba<=0, Fe<=0, ID<=1, Na<=1.2, Si<=0.4) [RHS<=1]` | #15030, #15423 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15126 `Ca <- (K<=0, Mg<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #14995, #14998, #15006, #15027, #15122, #15579, #15904 | condizione ridondante × 7 |
| RHS=Ca, soglia 1 | #15005 `Ca <- (K<=0.1, Mg<=0.7, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #14996, #14997, #15102, #15106 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15001 `Ca <- (K<=0.1, Mg<=1.2, Na<=0.2, Si<=0.8, Type<=0) [RHS<=1]` | #15034 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15002 `Ca <- (K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6, Type<=0) [RHS<=1]` | #15110, #15120, #15121 | condizione ridondante × 3 |
| RHS=Ca, soglia 1 | #15013 `Ca <- (K<=0.2, Mg<=1, Na<=0.9, Si<=0.4, Type<=0) [RHS<=1]` | #15003, #15023, #15109 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15004 `Ca <- (K<=0.2, Mg<=0.1, Na<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #15107 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15875 `Ca <- (Al<=0.4, K<=0.5, Mg<=1, Si<=0.2, Type<=0) [RHS<=1]` | #15011, #15057, #15059, #15086, #15087, #15886 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15127 `Ca <- (K<=0.2, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15012, #15088, #15112, #15128, #15897, #15899 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15014 `Ca <- (K<=1.2, Mg<=0, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15017, #15089 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15020 `Ca <- (K<=0.2, Mg<=1, Na<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #15099 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15572 `Ca <- (K<=0.1, Mg<=1.2, Na<=0, Type<=0) [RHS<=1]` | #15021, #15092, #15096, #15098 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15022 `Ca <- (K<=0.3, Mg<=0, Na<=0.7, Si<=0.7, Type<=0) [RHS<=1]` | #15104 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15025 `Ca <- (K<=0.2, Mg<=1, Na<=0.4, Si<=0.7, Type<=0) [RHS<=1]` | #15103 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15026 `Ca <- (K<=0.2, Mg<=1, Na<=0.7, Si<=0.6, Type<=0) [RHS<=1]` | #15080, #15100, #15101, #15105 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15035 `Ca <- (Al<=0.3, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15113 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.1, Na<=1.2, Si<=0.7, Type<=0) [RHS<=1]` | #15036, #15052, #15068, #15078, #15091, #15647 | sbilanciata × 6 |
| RHS=Ca, soglia 1 | #15873 `Ca <- (Al<=0.4, K<=0.1, Mg<=1.2, Si<=0.3, Type<=0) [RHS<=1]` | #15037, #15903 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15884 `Ca <- (Al<=0.1, K<=0.4, Mg<=1.1, Si<=0.9, Type<=0) [RHS<=1]` | #15041, #15044, #15045, #15048, #15049, #15050, #15073, #15529, #15536, #15537, #15540, #15623, #15626, #15629, #15869, #15870, #15880, #15883, #15885, #15889, #15890 | sbilanciata × 11; condizione ridondante × 10 |
| RHS=Ca, soglia 1 | #15534 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.6, Si<=1.2, Type<=0) [RHS<=1]` | #15042, #15624, #15877 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15530 `Ca <- (Al<=0, Ba<=0, Mg<=0.9, Si<=1.2, Type<=0) [RHS<=1]` | #15043, #15047, #15625, #15628, #15878 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15535 `Ca <- (Al<=0.1, Ba<=0, Mg<=0.7, Si<=1.1, Type<=0) [RHS<=1]` | #15046, #15627, #15879 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15531 `Ca <- (Al<=0, Ba<=0, Mg<=1.2, Si<=0.9, Type<=0) [RHS<=1]` | #15051, #15871 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15053 `Ca <- (Al<=0.2, K<=0.3, Mg<=1.2, Na<=0.3, Si<=0.8, Type<=0) [RHS<=1]` | #15630 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15055 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.4, Si<=0.6, Type<=0) [RHS<=1]` | #15054, #15056, #15631 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15058 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.7, Si<=0.4, Type<=0) [RHS<=1]` | #15082, #15634, #15646 | sbilanciata × 3 |
| RHS=Ca, soglia 1 | #15069 `Ca <- (Al<=0.3, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15094, #15621 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15070 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.9, Na<=0.2, Si<=1.2, Type<=0) [RHS<=1]` | #15072, #15637 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 1 | #15071 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15638 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15081 `Ca <- (Al<=0.3, K<=1.2, Mg<=1, Na<=0.2, Si<=0.7, Type<=0) [RHS<=1]` | #15076, #15641 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15093 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Na<=0.1, Si<=0.8, Type<=0) [RHS<=1]` | #15651 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15115 `Ca <- (Al<=0.4, K<=1.2, Mg<=1, Na<=0.3, Si<=0.1, Type<=4) [RHS<=1]` | #15654 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15157 `Ca <- (Al<=0.5, K<=0.2, Mg<=0.2, Si<=0.1) [RHS<=1]` | #15116 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15867 `Ca <- (Al<=0.2, K<=1.2, Mg<=1.2, Si<=0.1, Type<=1) [RHS<=1]` | #15124, #15528 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15132 `Ca <- (Al<=0, Ba<=0, Mg<=0.6, Na<=1.2, Type<=0) [RHS<=1]` | #15578 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15585 `Ca <- (Al<=0.1, K<=1.2, Mg<=0.4, Na<=0.7, Type<=0) [RHS<=1]` | #15133, #15134, #15586, #15587 | sbilanciata × 4 |
| RHS=Ca, soglia 1 | #15138 `Ca <- (Al<=0, Na<=0.4, Si<=0.1, Type<=0) [RHS<=1]` | #15446 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15172 `Ca <- (ID<=7, K<=0, Mg<=1.2, Na<=0.4, Si<=1.2) [RHS<=1]` | #15548 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15336 `Ca <- (ID<=2, K<=0.5, Mg<=0.2, Na<=1.2) [RHS<=1]` | #15176, #15220, #15665 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15333 `Ca <- (ID<=9, K<=0.3, Mg<=0.4, Na<=0.2) [RHS<=1]` | #15226 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15232 `Ca <- (Ba<=1, ID<=5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=1]` | #15554 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15243 `Ca <- (Ba<=0, ID<=7, Mg<=0.2, Na<=0.5, Si<=0.3) [RHS<=1]` | #15264 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15742 `Ca <- (Al<=0.8, ID<=1, Mg<=0.9, Si<=0.2) [RHS<=1]` | #15244, #15747, #15751 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15312 `Ca <- (Al<=0.2, ID<=9, Na<=0.2, Si<=0.1) [RHS<=1]` | #15279 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15293 `Ca <- (Al<=0.1, K<=0, Si<=0.3, Type<=0) [RHS<=1]` | #15581 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15304 `Ca <- (Al<=0.8, ID<=2, Na<=0.1, Si<=0.5) [RHS<=1]` | #15670, #15672, #15850 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15308 `Ca <- (Al<=0.2, ID<=12, Na<=0.2, Si<=0) [RHS<=1]` | #15852 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15310 `Ca <- (Al<=0.2, ID<=5, Na<=0.2, Si<=0.2) [RHS<=1]` | #15315 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15443 `Ca <- (Al<=0.2, K<=0, Na<=0.3, Si<=0.2) [RHS<=1]` | #15320 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15596 `Ca <- (ID<=8, K<=0.1, Na<=0) [RHS<=1]` | #15337, #15813 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15820 `Ca <- (Al<=0.1, Mg<=0.2, Na<=0.4, Si<=0.5) [RHS<=1]` | #15365, #15815 | condizione ridondante × 2 |
| RHS=Ca, soglia 1 | #15836 `Ca <- (Al<=0.1, Mg<=1, Na<=0.1, Si<=0.5) [RHS<=1]` | #15371, #15392, #15415, #15620 | condizione ridondante × 4 |
| RHS=Ca, soglia 1 | #15835 `Ca <- (Al<=0.4, Mg<=1.2, Na<=0, Si<=0.5) [RHS<=1]` | #15383 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15388 `Ca <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.7, Si<=0.1) [RHS<=1]` | #15387, #15389, #15541, #15644 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15412 `Ca <- (Al<=0.4, Ba<=0, Mg<=0, Na<=0.1, Si<=0.7) [RHS<=1]` | #15808 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15417 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Na<=0, Si<=0.9) [RHS<=1]` | #15802 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15424 `Ca <- (Al<=0.2, Ba<=0, ID<=12, Mg<=0.4, Na<=1) [RHS<=1]` | #15454, #15555, #15617 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15426 `Ca <- (Al<=0.1, Ba<=0, ID<=2, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15557 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15429 `Ca <- (Al<=0.5, Ba<=0, ID<=4, Mg<=0, Na<=0.5) [RHS<=1]` | #15498 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15433 `Ca <- (Al<=1.2, Ba<=0, ID<=2, Mg<=0.2, Na<=0.5) [RHS<=1]` | #15577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15795 `Ca <- (Al<=0.2, Ba<=0, K<=0, Mg<=0.4, Na<=1.2) [RHS<=1]` | #15474 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15503 `Ca <- (ID<=2, K<=0, Si<=0.6, Type<=0) [RHS<=1]` | #15661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15504 `Ca <- (ID<=1, K<=0, Si<=1.1, Type<=0) [RHS<=1]` | #15763, #15768, #15786 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 1 | #15567 `Ca <- (Al<=0.7, ID<=1, Si<=0.2) [RHS<=1]` | #15521 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15523 `Ca <- (Al<=0.2, Ba<=0, Mg<=1.2, Si<=0.4, Type<=0) [RHS<=1]` | #15858 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15539 `Ca <- (Al<=0.3, Ba<=0, Mg<=1, Si<=0.3, Type<=0) [RHS<=1]` | #15872 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15542 `Ca <- (Al<=0.2, ID<=12, K<=1.2, Mg<=0.4, Na<=0.3) [RHS<=1]` | #15543 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15570 `Ca <- (K<=0, Mg<=0.2, Na<=1.2, Type<=0) [RHS<=1]` | #15571 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15573 `Ca <- (K<=0.1, Mg<=0.4, Na<=0.2, Type<=0) [RHS<=1]` | #15583 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15575 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.4, Na<=0.3) [RHS<=1]` | #15675 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15602 `Ca <- (Al<=0.2, Ba<=1, ID<=12, K<=0, Mg<=1.2, Si<=1.1) [RHS<=1]` | #15615 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15603 `Ca <- (Al<=0.7, Ba<=1, ID<=12, K<=0, Mg<=1.2, Si<=0.4) [RHS<=1]` | #15713 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15604 `Ca <- (Al<=0.7, Ba<=0, ID<=12, K<=0, Mg<=1.2, Si<=0.6) [RHS<=1]` | #15616, #15738, #15739 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15609 `Ca <- (Al<=0.5, Ba<=1, ID<=12, K<=0.3, Mg<=0.2, Si<=0.3) [RHS<=1]` | #15914 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15680 `Ca <- (Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.3, Si<=0.6) [RHS<=1]` | #15676, #15684 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15685 `Ca <- (Ba<=0, ID<=8, K<=0.3, Mg<=0.2, Na<=0.6, Si<=1.2) [RHS<=1]` | #15686 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15692 `Ca <- (Ba<=0, ID<=8, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.9) [RHS<=1]` | #15689, #15725, #15737 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ca, soglia 1 | #15700 `Ca <- (Al<=0.6, Ba<=0, K<=0, Mg<=0.3, Na<=1.2, Type<=1) [RHS<=1]` | #15702 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15718 `Ca <- (Al<=1.2, Ba<=0, ID<=12, K<=0.1, Mg<=1.1, Na<=1.1, Si<=0.6) [RHS<=1]` | #15740 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15723 `Ca <- (Al<=0.6, Ba<=0, ID<=12, K<=0.2, Mg<=1, Na<=0.7, Si<=0.8) [RHS<=1]` | #15721, #15724 | sbilanciata × 2 |
| RHS=Ca, soglia 1 | #15734 `Ca <- (Al<=0.5, Ba<=0, ID<=11, K<=0.1, Mg<=1.1, Na<=1.2, Si<=0.6) [RHS<=1]` | #15728, #15729, #15730, #15732, #15733 | sbilanciata × 5 |
| RHS=Ca, soglia 1 | #15775 `Ca <- (Al<=0.3, ID<=5, K<=0.1, Si<=0.2) [RHS<=1]` | #15756 | condizione ridondante × 1 |
| RHS=Ca, soglia 1 | #15796 `Ca <- (Al<=0.5, Ba<=1, K<=0.1, Mg<=0.3, Na<=0.2) [RHS<=1]` | #15806 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15797 `Ca <- (Al<=0.6, Ba<=0, K<=0.1, Mg<=0, Na<=0.2) [RHS<=1]` | #15805 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15798 `Ca <- (Al<=0.2, Ba<=0, K<=0.2, Mg<=0.3, Na<=0.6) [RHS<=1]` | #15799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15804 `Ca <- (Al<=0.5, Ba<=1, K<=0.2, Mg<=0.3, Na<=0.1) [RHS<=1]` | #15817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15819 `Ca <- (Al<=0.2, Mg<=0.9, Na<=0.1, Si<=0.5) [RHS<=1]` | #15824 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 1 | #15881 `Ca <- (Al<=0.2, K<=0, Mg<=1.1, Si<=1.1, Type<=0) [RHS<=1]` | #15882, #15902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16126 `Ca <- (Al<=0.1, ID<=4, Mg<=0, Na<=0.3) [RHS<=0]` | #15920, #15923, #15969, #16051 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #15926 `Ca <- (Al<=0.1, ID<=6, Mg<=0.1, Na<=0.5, Si<=0.1) [RHS<=0]` | #15978, #15986, #16233 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16033 `Ca <- (ID<=3, K<=1.2, Mg<=0.1, Si<=0) [RHS<=0]` | #15927, #15928, #15933, #15935, #15953, #15954, #15955, #16158, #16159, #16316, #16396, #16401, #16410, #16415, #16417, #16433 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #15930 `Ca <- (Al<=0.8, ID<=10, Mg<=0, Na<=0.1, Si<=0.1) [RHS<=0]` | #16407, #16413, #16454 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #16295 `Ca <- (ID<=6, K<=0, Na<=0.3, Si<=0) [RHS<=0]` | #15932, #16064, #16087, #16095, #16096, #16097, #16198, #16296, #16301, #16328, #16408, #16430, #16440 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16127 `Ca <- (Al<=0, ID<=4, Mg<=0.5, Na<=0.5) [RHS<=0]` | #15947, #15961, #15962, #15963, #15971, #15989, #16128, #16129, #16134, #16146, #16178, #16180, #16206, #16481, #16488 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #15952 `Ca <- (Al<=0.1, ID<=12, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #16030, #16189, #16387 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #15956 `Ca <- (Al<=0.8, ID<=3, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #16466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16133 `Ca <- (Al<=0.1, ID<=1, Mg<=0.1, Na<=0.3) [RHS<=0]` | #15957, #15979 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #15967 `Ca <- (Al<=0.8, ID<=5, Mg<=0.2, Na<=0.1, Si<=0.1) [RHS<=0]` | #16441, #16468 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #15975 `Ca <- (Al<=0, Ba<=0, ID<=2, Mg<=0.6, Si<=1.2) [RHS<=0]` | #16005, #16006, #16009, #16046, #16047, #16056, #16230 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ca, soglia 0 | #16486 `Ca <- (Al<=0.1, ID<=2, Na<=0.3, Si<=0.2) [RHS<=0]` | #15980 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16458 `Ca <- (Ba<=0, ID<=4, Mg<=0.2, Na<=0.1, Si<=0.2) [RHS<=0]` | #15985 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #15996 `Ca <- (ID<=2, K<=0, Mg<=0.1, Na<=0.3) [RHS<=0]` | #16027, #16042, #16043, #16048, #16049, #16058, #16079, #16080, #16081, #16082, #16083, #16084, #16085, #16094, #16100, #16103, #16105, #16137, #16185, #16222, #16286, #16288, #16290, #16346, #16404, #16444 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #15997 `Ca <- (ID<=1, K<=0, Mg<=0.2, Na<=0.5) [RHS<=0]` | #16035, #16116, #16138, #16216, #16224, #16287, #16289, #16339, #16402, #16443, #16448 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Ca, soglia 0 | #16000 `Ca <- (ID<=1, K<=1.2, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16015 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16001 `Ca <- (ID<=2, K<=1.2, Mg<=0, Na<=0.1) [RHS<=0]` | #16012 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16191 `Ca <- (Al<=0.4, ID<=11, K<=0.3, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16002, #16188 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ca, soglia 0 | #16090 `Ca <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.1, Si<=0.2) [RHS<=0]` | #16029, #16098 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16034 `Ca <- (ID<=1, K<=0, Mg<=0, Si<=0.3) [RHS<=0]` | #16231, #16238, #16247, #16248 | condizione ridondante × 4 |
| RHS=Ca, soglia 0 | #16036 `Ca <- (Ba<=0, ID<=1, K<=0, Na<=0.6, Si<=0.5) [RHS<=0]` | #16052, #16086, #16102, #16117, #16151, #16164, #16215, #16280, #16336, #16389, #16405, #16431, #16435, #16492, #16493 | a parità di distanza, si tiene la prima nell'ordine del file × 8; condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #16039 `Ca <- (Al<=0.7, ID<=2, K<=0, Mg<=0.1, Na<=0.7) [RHS<=0]` | #16093, #16119, #16141, #16217, #16226, #16333, #16362, #16411 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16106 `Ca <- (Al<=0.1, ID<=1, Si<=0.2) [RHS<=0]` | #16041, #16120, #16156, #16218, #16229, #16335, #16367 | condizione ridondante × 7 |
| RHS=Ca, soglia 0 | #16050 `Ca <- (Al<=0.6, ID<=3, K<=0.1, Mg<=0.1, Na<=0.1) [RHS<=0]` | #16062, #16121 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16292 `Ca <- (ID<=1, K<=0.5, Na<=0.2, Si<=0.1) [RHS<=0]` | #16092 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16099 `Ca <- (Al<=0.3, ID<=5, K<=0, Na<=0.2, Si<=0.1) [RHS<=0]` | #16172, #16201, #16211, #16220, #16299, #16327, #16409, #16436, #16438 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ca, soglia 0 | #16135 `Ca <- (Al<=0, ID<=1, Mg<=0.6, Na<=1.2) [RHS<=0]` | #16398 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16257 `Ca <- (Al<=0.2, K<=0, Mg<=0.1, Na<=0.1, Si<=0.1) [RHS<=0]` | #16139, #16437 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16140 `Ca <- (Al<=0.4, ID<=12, K<=0.4, Mg<=0, Na<=0.3, Si<=0.1) [RHS<=0]` | #16187 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16143 `Ca <- (Al<=0.1, ID<=12, K<=0, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0]` | #16177 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16167 `Ca <- (Al<=0.3, ID<=12, K<=0, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #16145, #16208 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16148 `Ca <- (Al<=0.6, ID<=1, K<=0.5, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #16330 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16223 `Ca <- (Al<=0.5, ID<=3, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16149, #16150, #16155, #16237, #16279, #16338, #16494 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16232 `Ca <- (Al<=0.2, ID<=2, K<=0.4, Mg<=0.1, Si<=0.4) [RHS<=0]` | #16153, #16331, #16332 | condizione ridondante × 3 |
| RHS=Ca, soglia 0 | #16349 `Ca <- (Ba<=0, ID<=2, K<=0.1, Mg<=0.1, Na<=0.7, Si<=0.7) [RHS<=0]` | #16154, #16160 | sbilanciata × 2 |
| RHS=Ca, soglia 0 | #16416 `Ca <- (ID<=10, K<=0.4, Mg<=0.2, Na<=0.1, Si<=0) [RHS<=0]` | #16157, #16197, #16312, #16313, #16340 | condizione ridondante × 5 |
| RHS=Ca, soglia 0 | #16428 `Ca <- (ID<=3, K<=0.5, Mg<=0, Na<=0.3, Si<=0.5) [RHS<=0]` | #16161 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16406 `Ca <- (ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.5) [RHS<=0]` | #16162, #16163, #16429 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16225 `Ca <- (Al<=0.2, ID<=4, K<=0.5, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16170, #16171 | condizione ridondante × 2 |
| RHS=Ca, soglia 0 | #16235 `Ca <- (Al<=0.2, ID<=9, K<=0, Mg<=0.1, Si<=0.1) [RHS<=0]` | #16173 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16174 `Ca <- (Al<=0.1, ID<=12, K<=0, Mg<=0.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #16194, #16357, #16366 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ca, soglia 0 | #16359 `Ca <- (Ba<=0, ID<=6, K<=0.5, Mg<=0.1, Na<=0.3, Si<=0.1) [RHS<=0]` | #16190, #16360, #16395 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16421 `Ca <- (ID<=10, K<=0, Mg<=0.3, Na<=0.3, Si<=0.1) [RHS<=0]` | #16199, #16439 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16445 `Ca <- (Al<=0.3, ID<=1, K<=0.5, Si<=0.1) [RHS<=0]` | #16236 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16450 `Ca <- (Al<=0.2, ID<=1, K<=0.5, Si<=0.2) [RHS<=0]` | #16246 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16320 `Ca <- (Al<=0.2, K<=0, Mg<=0.2, Na<=0.4, Si<=0.1, Type<=0) [RHS<=0]` | #16326 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16329 `Ca <- (Ba<=0, ID<=12, K<=0.2, Mg<=0, Na<=0.3, Si<=0.3) [RHS<=0]` | #16341, #16358, #16385, #16390, #16394 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ca, soglia 0 | #16344 `Ca <- (Ba<=0, ID<=9, K<=0, Mg<=0.1, Na<=0.3, Si<=0.3) [RHS<=0]` | #16379 | condizione ridondante × 1 |
| RHS=Ca, soglia 0 | #16350 `Ca <- (Ba<=0, ID<=3, K<=0.1, Mg<=0.1, Na<=0.3, Si<=0.7) [RHS<=0]` | #16352 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16382 `Ca <- (Al<=0.2, Ba<=0, ID<=12, K<=0, Mg<=0.4, Na<=0.4, Si<=0.2) [RHS<=0]` | #16386 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16383 `Ca <- (Al<=0.3, Ba<=0, ID<=12, K<=0.4, Mg<=0.1, Na<=0.3, Si<=0.2) [RHS<=0]` | #16388 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ca, soglia 0 | #16477 `Ca <- (Al<=0.1, ID<=4, Na<=0.2, Si<=0.1) [RHS<=0]` | #16480 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 3 | #16498 `Ba <- (Ca<=12) [RHS<=3]` | #16496, #16500, #16501, #16502, #16504 | sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16759 `Ba <- (ID<=12, K<=0.5, Na<=0.6) [RHS<=2]` | #16505, #16681 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16506 `Ba <- (Al<=0.2, Na<=1, Si<=0.1) [RHS<=2]` | #16532, #16546 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16779 `Ba <- (Mg<=1.2, Si<=0) [RHS<=2]` | #16507, #16545, #16619, #16670, #16737, #16815 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16528 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #16508, #16801 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16679 `Ba <- (Al<=0, Mg<=1.2, Na<=1.2) [RHS<=2]` | #16509, #16547, #16638 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16510 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #16568, #16604, #16773 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16512 `Ba <- (Al<=0.1, Na<=1, Si<=0.2) [RHS<=2]` | #16585, #16688 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16827 `Ba <- (Al<=0.1, Ca<=2, Type<=3) [RHS<=2]` | #16515, #16520, #16521, #16523, #16593, #16636, #16644, #16645, #16662, #16684, #16719, #16746, #16764, #16767, #16769, #16792, #16798, #16810, #16830 | condizione ridondante × 14; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #16756 `Ba <- (Al<=0.1, K<=0.3, Mg<=1.2) [RHS<=2]` | #16519, #16598, #16659, #16678, #16720, #16790, #16791, #16809, #16851 | condizione ridondante × 7; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16735 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #16522, #16571, #16573, #16717, #16738, #16747 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16803 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #16525, #16643 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16526 `Ba <- (Al<=1.2, Na<=0.4, Type<=0) [RHS<=2]` | #16766 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16527 `Ba <- (Al<=0.1, Na<=1.2, Type<=0) [RHS<=2]` | #16828 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16529 `Ba <- (Al<=0, Na<=1.2, Type<=4) [RHS<=2]` | #16599, #16657, #16774 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16530 `Ba <- (Al<=0.5, Si<=1.2, Type<=0) [RHS<=2]` | #16603 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16531 `Ba <- (Al<=1, Si<=0.4, Type<=0) [RHS<=2]` | #16667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16826 `Ba <- (Al<=0, Ca<=4, Type<=1) [RHS<=2]` | #16533, #16793, #16829 | sbilanciata × 1; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16740 `Ba <- (K<=0.5, Mg<=1.2, Na<=0.6) [RHS<=2]` | #16535, #16538, #16541, #16575, #16627, #16642, #16646, #16647, #16749, #16754, #16782, #16807, #16808, #16811 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16814 `Ba <- (Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16536, #16594, #16637, #16651, #16755, #16786, #16788, #16852 | condizione ridondante × 8 |
| RHS=Ba, soglia 2 | #16615 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #16537, #16542, #16639, #16665, #16713 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #16540 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #16590, #16609, #16694 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16614 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #16543, #16544, #16715 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16697 `Ba <- (Al<=0.4, K<=1.2, Na<=0.7, Si<=0.5) [RHS<=2]` | #16548, #16588, #16628 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16777 `Ba <- (Al<=0.5, Ca<=2, Si<=1.2, Type<=3) [RHS<=2]` | #16549, #16557, #16582, #16620, #16721, #16724 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16710 `Ba <- (K<=1.2, Na<=0.6, Si<=1.2, Type<=4) [RHS<=2]` | #16550 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16711 `Ba <- (K<=1.1, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16551, #16552, #16576, #16655 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16813 `Ba <- (Ca<=2, Si<=0.4, Type<=3) [RHS<=2]` | #16553, #16565, #16653, #16664, #16707, #16709 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16563 `Ba <- (Al<=0.6, K<=1.2, Na<=0.9, Si<=0.7, Type<=4) [RHS<=2]` | #16554, #16623 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16778 `Ba <- (Al<=0.2, Ca<=1, Si<=1.2, Type<=4) [RHS<=2]` | #16555, #16581, #16621, #16632, #16654, #16658, #16722, #16763 | condizione ridondante × 5; sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16622 `Ba <- (Al<=0.4, Ca<=2, Na<=1.1, Si<=0.7, Type<=4) [RHS<=2]` | #16556, #16562, #16723, #16725, #16726 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16652 `Ba <- (Al<=0.3, K<=1.2, Si<=1.2, Type<=1) [RHS<=2]` | #16558, #16559 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16561 `Ba <- (Al<=0.4, K<=0.8, Na<=1.2, Si<=1.2, Type<=3) [RHS<=2]` | #16560, #16583 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16699 `Ba <- (Al<=0.5, K<=0.8, Na<=1, Si<=0.1) [RHS<=2]` | #16564, #16570, #16624, #16660, #16661, #16698, #16702, #16772, #16776 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16566 `Ba <- (Al<=0.4, K<=0.8, Na<=1.1, Si<=0.4, Type<=4) [RHS<=2]` | #16625 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16775 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #16567, #16626, #16634 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16700 `Ba <- (Al<=0.6, K<=0.8, Na<=0.9, Si<=0.2) [RHS<=2]` | #16569, #16631 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16849 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #16574, #16591, #16739, #16765, #16847 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16820 `Ba <- (K<=0.3, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16577, #16601, #16606, #16608, #16617, #16729, #16730, #16731, #16819, #16839 | sbilanciata × 6; condizione ridondante × 4 |
| RHS=Ba, soglia 2 | #16732 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #16578, #16708, #16817, #16842 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16672 `Ba <- (Ca<=3, Mg<=1.2, Si<=0.2) [RHS<=2]` | #16579, #16600, #16605, #16714, #16728, #16818 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16716 `Ba <- (Ca<=4, Mg<=1.2, Na<=0.1) [RHS<=2]` | #16580, #16675 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16584 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #16610, #16629, #16686 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16687 `Ba <- (Al<=0.2, K<=1.2, Na<=1, Si<=0.2) [RHS<=2]` | #16586, #16690 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16587 `Ba <- (Al<=0.4, Ca<=2, Na<=0.8, Si<=0.3) [RHS<=2]` | #16611, #16630, #16701 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16693 `Ba <- (Al<=0.2, K<=1.2, Na<=0.7, Si<=0.7) [RHS<=2]` | #16589, #16695, #16696 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #16597 `Ba <- (Ca<=1, ID<=12, Si<=1.2) [RHS<=2]` | #16595, #16663 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16666 `Ba <- (Na<=0.9, Si<=1.2, Type<=0) [RHS<=2]` | #16602, #16804, #16816 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #16616 `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | #16607, #16618, #16750, #16751, #16785 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16836 `Ba <- (Ca<=2, Na<=0.4, Si<=0.5) [RHS<=2]` | #16613, #16718, #16748 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16706 `Ba <- (K<=1.2, Na<=0.9, Si<=1.2, Type<=3) [RHS<=2]` | #16633, #16656, #16712, #16781 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16673 `Ba <- (Ca<=2, Mg<=1.2, Si<=1.2) [RHS<=2]` | #16635, #16705, #16752, #16753, #16784, #16787 | condizione ridondante × 6 |
| RHS=Ba, soglia 2 | #16824 `Ba <- (Al<=0.2, Mg<=1.2, Na<=1, Si<=0.3) [RHS<=2]` | #16640, #16806 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16648 `Ba <- (Al<=0.6, ID<=12, K<=0) [RHS<=2]` | #16822 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16668 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #16832 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16669 `Ba <- (Na<=0, Si<=1.2, Type<=4) [RHS<=2]` | #16834 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16799 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #16676, #16677, #16683, #16691, #16692, #16761 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16680 `Ba <- (Al<=1, K<=0.6, Si<=0.4) [RHS<=2]` | #16841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16682 `Ba <- (Al<=1.2, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #16789 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16685 `Ba <- (Al<=0.2, K<=0.6, Na<=1.2, Si<=1.2) [RHS<=2]` | #16689, #16762 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16797 `Ba <- (Al<=0.2, K<=0.9, Na<=0.4) [RHS<=2]` | #16703, #16760 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16848 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #16733 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16741 `Ba <- (Al<=1, ID<=12, Si<=1.2) [RHS<=2]` | #16837 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #16758 `Ba <- (ID<=12, K<=0.1, Na<=1.2) [RHS<=2]` | #16745, #16783 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #16757 `Ba <- (Al<=0.2, K<=0.1, Mg<=1.2) [RHS<=2]` | #16770, #16805, #16825, #16831 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #16833 `Ba <- (Ca<=3, Na<=0.4, Si<=0.1) [RHS<=2]` | #16780 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #16802 `Ba <- (Al<=0.4, K<=0.1, Na<=1.2) [RHS<=2]` | #16795, #16796 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #16846 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #16840 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16854 `Ba <- (Al<=0.7, ID<=12, Na<=0) [RHS<=1]` | #17335, #17424, #17574 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16857 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #17409, #17427, #17486 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17428 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #16858, #17280, #17299, #17576, #17577 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17492 `Ba <- (Al<=0.4, Mg<=1, Na<=0.6, Type<=0) [RHS<=1]` | #16859, #16939, #17045, #17047, #17051, #17504 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16949 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #16860, #16883, #16899, #16940, #16974, #17265, #17328, #17330, #17412, #17416, #17417, #17464 | condizione ridondante × 12 |
| RHS=Ba, soglia 1 | #17354 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #16861, #16889, #16890, #16916, #17077 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16971 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #16862, #17399 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17232 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #16863, #17065, #17240, #17305 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17402 `Ba <- (Al<=0.4, ID<=10, Si<=0.5) [RHS<=1]` | #16864, #16866, #16952, #16960, #16996, #16998, #17058, #17237, #17247, #17256, #17405, #17524, #17544, #17546 | condizione ridondante × 13; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17073 `Ba <- (Ca<=2, ID<=12, Na<=0.1, Si<=1.2) [RHS<=1]` | #16865, #16879, #16934, #16963, #16968, #17060, #17250, #17252, #17281, #17341, #17395 | sbilanciata × 7; condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17352 `Ba <- (ID<=12, K<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16867, #16868, #16869, #17526 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #16870 `Ba <- (Al<=0.8, Na<=0.4, Si<=0) [RHS<=1]` | #17109, #17141, #17153, #17155, #17313, #17333, #17334 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17156 `Ba <- (K<=1.1, Na<=0.1, Si<=0.1) [RHS<=1]` | #16872, #17332 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16874 `Ba <- (Al<=0.2, Na<=0.6, Si<=0.1) [RHS<=1]` | #17570 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16875 `Ba <- (Al<=0.5, Na<=0.6, Si<=0) [RHS<=1]` | #17154, #17422, #17565 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16877 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #17206, #17309, #17322, #17564 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17072 `Ba <- (Ca<=2, ID<=11, Na<=0.2, Si<=1.2) [RHS<=1]` | #16880, #16956, #17285 | sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16881 `Ba <- (Ca<=1, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #16882, #17284, #17338, #17396 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17013 `Ba <- (Ca<=0, K<=0.1, Type<=3) [RHS<=1]` | #16884, #16887, #17446, #17447, #17452, #17497, #17516 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17278 `Ba <- (Ca<=0, Mg<=1.2, Si<=1.2) [RHS<=1]` | #16885, #16886, #16907, #16927, #16972, #17027, #17029, #17030, #17032, #17034, #17037, #17039, #17042, #17043, #17118, #17119, #17120, #17121, #17122, #17127, #17128, #17129, #17130, #17131, #17132, #17133, #17134, #17137, #17138, #17139, #17159, #17160, #17161, #17162, #17163, #17164, #17165, #17166, #17167, #17168, #17169, #17170, #17173, #17176, #17178, #17179, #17180, #17181, #17182, #17194, #17195, #17196, #17198, #17199, #17266, #17267, #17268, #17300, #17301, #17324, #17325, #17345, #17358, #17359, #17360, #17361, #17362, #17363, #17364, #17365, #17366, #17367, #17368, #17369, #17371, #17372, #17373, #17375, #17377, #17378, #17379, #17380, #17421, #17444, #17445, #17450, #17457, #17458, #17465, #17466, #17467, #17472, #17520 | condizione ridondante × 87; sbilanciata × 6 |
| RHS=Ba, soglia 1 | #17531 `Ba <- (Al<=0.2, Ca<=1, ID<=12, K<=0.1) [RHS<=1]` | #16888, #17061, #17151, #17248, #17263, #17273, #17549 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17415 `Ba <- (Al<=0.1, Ca<=0, Mg<=0.8) [RHS<=1]` | #16891, #16892, #17028, #17031, #17078, #17124, #17175, #17177, #17355, #17356, #17374, #17376, #17529 | condizione ridondante × 13 |
| RHS=Ba, soglia 1 | #16893 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #16946, #17456 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17290 `Ba <- (Al<=0, K<=0.1, Si<=0.5) [RHS<=1]` | #16894, #17147, #17214, #17294, #17319, #17440, #17494, #17508 | condizione ridondante × 6; sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16895 `Ba <- (Al<=0.1, K<=0.7, Na<=0.6, Type<=0) [RHS<=1]` | #16938 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17097 `Ba <- (Al<=0.1, Mg<=1.2, Type<=0) [RHS<=1]` | #16896, #17495 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17329 `Ba <- (K<=1.2, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #16897, #17083, #17347, #17419 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16948 `Ba <- (K<=0.1, Na<=1.2, Type<=0) [RHS<=1]` | #16898, #17014, #17453, #17500, #17502 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16900 `Ba <- (ID<=10, K<=1.2, Mg<=0.3, Si<=0.2) [RHS<=1]` | #16987, #17389 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17296 `Ba <- (ID<=10, K<=0.4, Si<=0.4) [RHS<=1]` | #16901, #17193 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17475 `Ba <- (Ca<=3, ID<=8, K<=0.1) [RHS<=1]` | #16902, #17410, #17429 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16920 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #16903, #17271, #17471, #17552 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17110 `Ba <- (Ca<=1, K<=0.4, Mg<=1.2, Si<=0.4) [RHS<=1]` | #16905, #17205 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17276 `Ba <- (Ca<=2, Mg<=1.2, Si<=0.1) [RHS<=1]` | #16906, #17004 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #16908 `Ba <- (Ca<=2, Mg<=0.7, Na<=0.2, Si<=0.5) [RHS<=1]` | #16910, #17010 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16909 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #16914, #17112, #17113, #17209, #17490 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17385 `Ba <- (K<=0.3, Si<=1.2, Type<=0) [RHS<=1]` | #16911, #16913, #16975, #17079, #17082, #17084, #17085, #17090, #17098, #17114, #17218, #17331, #17580, #17582, #17583, #17584, #17591 | condizione ridondante × 17 |
| RHS=Ba, soglia 1 | #17507 `Ba <- (Al<=0.3, Mg<=1, Si<=1.2, Type<=0) [RHS<=1]` | #16912, #17046, #17212, #17506 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16973 `Ba <- (Ca<=2, K<=0.3, Si<=0.1, Type<=3) [RHS<=1]` | #16915, #16944, #17213, #17317, #17589 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17559 `Ba <- (Ca<=1, Na<=0.4, Si<=0.4) [RHS<=1]` | #16919, #17044, #17314, #17320, #17557 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17321 `Ba <- (Al<=1.2, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #16921, #16922, #16942, #16945, #17003, #17008, #17269, #17311, #17481 | condizione ridondante × 6; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16923 `Ba <- (Ca<=1, K<=0, Na<=1.1, Si<=0.2) [RHS<=1]` | #17435 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16924 `Ba <- (Ca<=2, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #16941, #16943, #17136, #17270, #17315, #17468, #17469 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #16925 `Ba <- (Ca<=1, K<=0, Na<=0.6, Si<=0.4) [RHS<=1]` | #17001, #17002, #17009, #17312 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17292 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #16926, #17216, #17217, #17310, #17434, #17572 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17015 `Ba <- (Ca<=0, K<=0, Type<=5) [RHS<=1]` | #16928, #17443, #17461, #17573 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17340 `Ba <- (Al<=1.2, ID<=11, K<=0.6, Na<=0.5) [RHS<=1]` | #16929, #16976, #17070, #17188, #17274, #17283, #17286, #17306, #17384, #17391, #17392, #17394, #17547, #17548 | condizione ridondante × 11; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17258 `Ba <- (Al<=0.7, Ca<=1, ID<=6, Si<=1.2) [RHS<=1]` | #16930, #17055, #17062, #17264, #17513, #17538 | condizione ridondante × 3; sbilanciata × 3 |
| RHS=Ba, soglia 1 | #17297 `Ba <- (ID<=9, K<=0.4, Si<=1.2) [RHS<=1]` | #16931, #16933, #16993, #17189, #17431, #17488, #17489, #17535, #17540, #17542 | condizione ridondante × 9; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17539 `Ba <- (Al<=0.6, ID<=10, K<=0.6, Si<=1.2) [RHS<=1]` | #16932, #17541 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17067 `Ba <- (Ca<=1, ID<=12, Na<=0.8, Si<=0.4) [RHS<=1]` | #16935, #16991, #17254, #17485 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17476 `Ba <- (Ca<=1, ID<=11, K<=0.1) [RHS<=1]` | #16936, #16988, #17187, #17211, #17282, #17342, #17530 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17080 `Ba <- (K<=0.8, Mg<=0.3, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #16937, #17087, #17100, #17101, #17102, #17581, #17586, #17587, #17588 | sbilanciata × 6; condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #16947 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #17107, #17346, #17411, #17463, #17491 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #17401 `Ba <- (Al<=0.7, ID<=2, Si<=0.9) [RHS<=1]` | #16950, #17064, #17231, #17253, #17511, #17521, #17575 | condizione ridondante × 6; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #16951 `Ba <- (Al<=0.5, ID<=9, Mg<=1, Na<=0.5) [RHS<=1]` | #17053, #17235, #17543 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17382 `Ba <- (ID<=4, K<=0.1) [RHS<=1]` | #16953, #17068, #17224, #17226, #17233 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #16954 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #16955, #17052, #17069, #17229, #17234, #17303, #17454, #17487, #17545 | condizione ridondante × 5; sbilanciata × 4 |
| RHS=Ba, soglia 1 | #16958 `Ba <- (Al<=0.2, ID<=12, Mg<=1.2, Na<=0.3) [RHS<=1]` | #17243, #17337 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #16959 `Ba <- (Al<=0.4, ID<=11, Mg<=1.2, Na<=0.4) [RHS<=1]` | #17242, #17245 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17149 `Ba <- (Al<=0.1, ID<=10, Mg<=1.2) [RHS<=1]` | #16961, #16962, #16999, #17219, #17246, #17339, #17408, #17527, #17528, #17533, #17551 | condizione ridondante × 9; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #16966 `Ba <- (Al<=0.8, ID<=7, Mg<=1, Na<=0.4) [RHS<=1]` | #16964, #17251, #17550 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16967 `Ba <- (Al<=0.5, ID<=11, Mg<=1.2, Na<=0.2) [RHS<=1]` | #17059, #17230, #17241, #17455 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17349 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #16969, #17348, #17398 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17519 `Ba <- (Al<=1.2, Ca<=1, Mg<=0.1, Na<=0.6) [RHS<=1]` | #16970, #17483 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #16983 `Ba <- (Al<=1, ID<=10, K<=1.2, Mg<=0, Si<=1.2) [RHS<=1]` | #16977, #17190 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17514 `Ba <- (Ca<=1, ID<=12, Mg<=0.3, Si<=1.2) [RHS<=1]` | #16978, #16979, #16980, #16984, #16985, #16986, #17191, #17192, #17388 | condizione ridondante × 9 |
| RHS=Ba, soglia 1 | #17262 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Si<=0.5) [RHS<=1]` | #16981, #16995, #17479 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17150 `Ba <- (Al<=0.7, Ca<=1, ID<=11, Mg<=1, Si<=1.2) [RHS<=1]` | #16982, #17054, #17152, #17351 | sbilanciata × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #16989 `Ba <- (Al<=0.1, ID<=4, Na<=1.2, Type<=0) [RHS<=1]` | #17227, #17336 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17425 `Ba <- (ID<=4, K<=1.2, Na<=0.4) [RHS<=1]` | #16990, #17228, #17578 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17095 `Ba <- (Ca<=0, ID<=12, Si<=0.5) [RHS<=1]` | #16992, #17056, #17057, #17074, #17075, #17076, #17096, #17259, #17260, #17261, #17477, #17579 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17407 `Ba <- (Al<=0.6, ID<=12, Si<=0.2) [RHS<=1]` | #16994, #17275, #17536, #17537 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17239 `Ba <- (Al<=0.7, ID<=12, Na<=0.5, Si<=0.3) [RHS<=1]` | #16997, #17071 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17343 `Ba <- (Ca<=2, Mg<=0.7, Na<=0) [RHS<=1]` | #17005, #17418 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17006 `Ba <- (Al<=0.9, K<=1.2, Mg<=0.4, Na<=0.4, Si<=0.5) [RHS<=1]` | #17011, #17103 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17007 `Ba <- (Al<=0.7, K<=1.2, Mg<=0.7, Na<=0.5, Si<=0.5) [RHS<=1]` | #17104 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17291 `Ba <- (Al<=0.2, K<=0.3, Si<=0.2) [RHS<=1]` | #17012, #17142, #17208, #17509, #17555, #17567 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17016 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #17501 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17558 `Ba <- (Ca<=2, Na<=0.2, Si<=0.4) [RHS<=1]` | #17017, #17019, #17316 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17021 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #17018, #17184 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17022 `Ba <- (Al<=0.4, Ca<=1, Na<=0.6, Si<=0.4) [RHS<=1]` | #17135, #17140, #17185, #17381 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17413 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #17023, #17207, #17353, #17441, #17442, #17460, #17496, #17517 | condizione ridondante × 7; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17024 `Ba <- (Al<=0.3, Ca<=0, Na<=1.2, Si<=0.5) [RHS<=1]` | #17117, #17123, #17125, #17126 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17561 `Ba <- (Ca<=0, Na<=0.5, Si<=0.4) [RHS<=1]` | #17025, #17033, #17116, #17174, #17562 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17157 `Ba <- (K<=0, Na<=1.2, Si<=0) [RHS<=1]` | #17026, #17093, #17293, #17387, #17473, #17571 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 1 | #17563 `Ba <- (Ca<=0, Na<=1, Si<=0.1) [RHS<=1]` | #17035, #17036, #17171, #17172, #17200, #17370, #17470 | condizione ridondante × 7 |
| RHS=Ba, soglia 1 | #17459 `Ba <- (Ca<=0, Na<=0.3, Type<=5) [RHS<=1]` | #17038, #17041, #17302, #17420, #17449, #17560 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17327 `Ba <- (Al<=0.6, Ca<=0, Na<=0.2) [RHS<=1]` | #17040, #17201, #17451, #17474 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17105 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #17048, #17049, #17050, #17505 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17257 `Ba <- (Al<=0.4, Ca<=1, ID<=11, Si<=1.2) [RHS<=1]` | #17063, #17480 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17406 `Ba <- (Al<=0.7, ID<=7, Si<=0.3) [RHS<=1]` | #17066, #17238, #17244, #17304, #17512, #17523 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #17503 `Ba <- (Al<=0.8, Mg<=1.2, Si<=0.1, Type<=0) [RHS<=1]` | #17081, #17088, #17106 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17086 `Ba <- (K<=1.2, Mg<=0, Na<=1.2, Si<=1.2, Type<=0) [RHS<=1]` | #17099, #17585 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17089 `Ba <- (K<=1.2, Mg<=0.3, Si<=0.2, Type<=0) [RHS<=1]` | #17590 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17386 `Ba <- (K<=0.3, Si<=0, Type<=1) [RHS<=1]` | #17091, #17510 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17092 `Ba <- (K<=0.4, Mg<=0.2, Si<=0, Type<=4) [RHS<=1]` | #17111, #17144 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #17094 `Ba <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=1]` | #17295, #17400 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #17108 `Ba <- (Al<=0.4, Na<=0.4, Si<=1.2, Type<=0) [RHS<=1]` | #17493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #17566 `Ba <- (Al<=0.2, Mg<=1.2, Na<=0.5, Si<=0.4) [RHS<=1]` | #17115, #17568 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #17289 `Ba <- (Al<=0.3, K<=0.3, Si<=0.1) [RHS<=1]` | #17145, #17215, #17318 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17220 `Ba <- (Al<=0.6, ID<=10, K<=0) [RHS<=1]` | #17148, #17272, #17534 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17462 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #17183 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17393 `Ba <- (Al<=1.2, ID<=12, K<=1.2, Mg<=0.7, Na<=0.3) [RHS<=1]` | #17186, #17390 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17308 `Ba <- (Al<=0.4, K<=1.2, Na<=0.6, Si<=0.2) [RHS<=1]` | #17197, #17553, #17554 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17323 `Ba <- (Al<=0.1, Ca<=0, Na<=1.2) [RHS<=1]` | #17202, #17436, #17498, #17518 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #17221 `Ba <- (Al<=0.4, ID<=10, K<=0.1) [RHS<=1]` | #17532 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17287 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #17222 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17404 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #17236, #17255, #17522 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #17403 `Ba <- (Al<=0.6, ID<=10, Si<=0.3) [RHS<=1]` | #17249, #17525 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17277 `Ba <- (Ca<=1, Mg<=0.3, Si<=0.9) [RHS<=1]` | #17357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17426 `Ba <- (ID<=10, K<=0.7, Na<=0.1) [RHS<=1]` | #17298, #17484 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #17350 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #17397 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #17423 `Ba <- (K<=1.2, Mg<=0.4, Na<=0.1, Si<=0.1) [RHS<=1]` | #17569 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17593 `Ba <- (Al<=0, ID<=12, Na<=0.5) [RHS<=0]` | #17659, #17660, #17661, #17662, #17673, #17674, #17675, #17676, #17677, #17698, #17699, #17701, #17737, #17738, #17739, #17740, #17790, #17791, #17792, #17793, #17794, #17799, #17800, #17801, #17811, #17812, #17813, #17814, #17815, #17845, #17847, #17848, #17880, #17884, #17885 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17743 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17596, #17597, #17612, #17690, #17693, #17696, #17788, #17805, #17810, #17868, #17883 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17869 `Ba <- (Al<=0.3, ID<=5, Na<=0.4, Si<=0.1) [RHS<=0]` | #17598, #17667, #17672, #17695, #17732, #17734, #17787 | condizione ridondante × 7 |
| RHS=Ba, soglia 0 | #17863 `Ba <- (Al<=0.3, ID<=12, Na<=0.3, Si<=0.1) [RHS<=0]` | #17599, #17670, #17731, #17735, #17856 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #17601 `Ba <- (Al<=0.6, Na<=0, Si<=0.1) [RHS<=0]` | #17842 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17604 `Ba <- (Al<=0.2, Na<=0.6, Si<=0) [RHS<=0]` | #17618, #17621, #17715, #17723, #17729, #17779, #17818, #17837, #17840 | condizione ridondante × 9 |
| RHS=Ba, soglia 0 | #17606 `Ba <- (Al<=0, K<=0.3, Si<=0) [RHS<=0]` | #17835 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17607 `Ba <- (ID<=2, K<=0, Si<=0.1) [RHS<=0]` | #17807 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17608 `Ba <- (ID<=2, K<=1.2, Si<=0) [RHS<=0]` | #17655, #17796 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17609 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #17644, #17760, #17761 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17635 `Ba <- (Al<=0.1, ID<=10, K<=0, Na<=1) [RHS<=0]` | #17610, #17664, #17682, #17809, #17843, #17890 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17704 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=1) [RHS<=0]` | #17611, #17650, #17744, #17746, #17747, #17759 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17613 `Ba <- (Al<=0.1, K<=0.3, Na<=0.1, Si<=0.3) [RHS<=0]` | #17716 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17614 `Ba <- (Al<=0, K<=0.3, Na<=1, Si<=0.4) [RHS<=0]` | #17755, #17775, #17776 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17615 `Ba <- (Al<=0.1, K<=0.3, Na<=1, Si<=0.1) [RHS<=0]` | #17777 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17616 `Ba <- (Al<=0.1, K<=0, Na<=1, Si<=0.2) [RHS<=0]` | #17624, #17685, #17714, #17778 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 0 | #17617 `Ba <- (Al<=0.2, K<=0, Na<=0.6, Si<=0.1) [RHS<=0]` | #17620 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17619 `Ba <- (Al<=0.2, K<=0.3, Na<=0, Si<=0.4) [RHS<=0]` | #17841 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17622 `Ba <- (Al<=0.1, K<=0, Na<=0.1, Si<=0.4) [RHS<=0]` | #17712, #17722 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17623 `Ba <- (Al<=0, K<=0, Na<=1, Si<=0.5) [RHS<=0]` | #17648, #17663, #17700, #17720, #17727, #17758, #17789, #17802, #17804, #17816, #17827, #17829, #17831, #17844, #17889 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Ba, soglia 0 | #17625 `Ba <- (Al<=0.3, K<=0.3, Na<=0.1, Si<=0.1) [RHS<=0]` | #17717 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17626 `Ba <- (Al<=0.2, Ca<=0, Na<=0) [RHS<=0]` | #17767 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17706 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.2, Si<=0.5) [RHS<=0]` | #17631 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17632 `Ba <- (Al<=0.2, ID<=12, K<=1.2, Na<=0) [RHS<=0]` | #17858, #17874 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17849 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #17634 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17636 `Ba <- (Al<=0.1, ID<=12, K<=0.7, Na<=0.1) [RHS<=0]` | #17657, #17678, #17736, #17798, #17857 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17703 `Ba <- (Al<=0, Ca<=1, ID<=3) [RHS<=0]` | #17637, #17638, #17846, #17850, #17851, #17878 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #17639 `Ba <- (Al<=0.1, Ca<=1, ID<=12, K<=0, Si<=0.3) [RHS<=0]` | #17683 | condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17645 `Ba <- (Al<=0, K<=0.3, Na<=1, Type<=0) [RHS<=0]` | #17879, #17888 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 0 | #17653 `Ba <- (Al<=0.2, ID<=12, Si<=0) [RHS<=0]` | #17654, #17762, #17865 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17808 `Ba <- (Al<=0.1, ID<=12, K<=0, Si<=0.2) [RHS<=0]` | #17658, #17669, #17679, #17702 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #17665 `Ba <- (Al<=0.2, ID<=8, K<=1.2, Na<=0.8, Si<=0.1) [RHS<=0]` | #17694, #17730, #17786 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #17860 `Ba <- (Al<=0.3, ID<=9, Na<=0.3, Si<=0.1) [RHS<=0]` | #17666, #17668, #17733, #17855 | condizione ridondante × 4 |
| RHS=Ba, soglia 0 | #17671 `Ba <- (Al<=0.2, ID<=3, K<=0, Na<=0.8, Si<=0.8) [RHS<=0]` | #17697 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17774 `Ba <- (Al<=0.1, Ca<=1, K<=0, Na<=0.8, Si<=0.3) [RHS<=0]` | #17684, #17757 | sbilanciata × 2 |
| RHS=Ba, soglia 0 | #17781 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #17687, #17707, #17783, #17834, #17852, #17853 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17833 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0, Si<=0.6) [RHS<=0]` | #17688, #17854 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17870 `Ba <- (Al<=0.2, ID<=5, Na<=0.5, Si<=0.1) [RHS<=0]` | #17689, #17692 | condizione ridondante × 2 |
| RHS=Ba, soglia 0 | #17832 `Ba <- (Al<=0.2, Mg<=0, Na<=0.5, Si<=0.1) [RHS<=0]` | #17705, #17709, #17728, #17822, #17823 | condizione ridondante × 5 |
| RHS=Ba, soglia 0 | #17780 `Ba <- (Al<=0.1, K<=0.4, Mg<=0, Si<=0.1) [RHS<=0]` | #17708, #17754, #17817, #17824, #17887 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17710 `Ba <- (Al<=0.1, K<=0, Mg<=0, Na<=0.8, Si<=0.2) [RHS<=0]` | #17721 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17711 `Ba <- (Al<=0.2, K<=0.3, Mg<=0.3, Na<=0.5, Si<=0.1) [RHS<=0]` | #17718 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17713 `Ba <- (Al<=0.1, K<=0, Mg<=0.3, Na<=0.5, Si<=0.5) [RHS<=0]` | #17756 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17750 `Ba <- (ID<=2, K<=1.2, Na<=0.2, Si<=0.1) [RHS<=0]` | #17873 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17871 `Ba <- (Al<=0.1, ID<=12, Na<=0.5, Si<=0.1) [RHS<=0]` | #17795, #17881 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #17830 `Ba <- (Al<=0.1, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0]` | #17828, #17836 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #17900 `Fe <- (Type<=12) [RHS<=1]` | #17892, #17893, #17894, #17895, #17896, #17897, #17898 | sbilanciata × 7 |
| RHS=Fe, soglia 0 | #17902 `Fe <- (Al<=0.2, ID<=12, Na<=1.2) [RHS<=0]` | #17982, #17991, #18015, #18016, #18139 | sbilanciata × 3; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17952 `Fe <- (Al<=0.5, ID<=4, Type<=0) [RHS<=0]` | #17903, #18017 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18079 `Fe <- (ID<=3, Mg<=0.7) [RHS<=0]` | #17904, #17953, #18018 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #17905 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #18102, #18164 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18062 `Fe <- (ID<=4, K<=0.3) [RHS<=0]` | #17906, #18010 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17909 `Fe <- (Al<=0.5, Na<=0.5, Si<=0.4) [RHS<=0]` | #17913 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17910 `Fe <- (Al<=0.4, Na<=0.8, Si<=0.4) [RHS<=0]` | #17944 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17928 `Fe <- (Al<=0.4, Si<=0.2, Type<=2) [RHS<=0]` | #17911, #17941, #17946 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17912 `Fe <- (Al<=1.2, Na<=0.3, Si<=0.2) [RHS<=0]` | #17999, #18153 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17945 `Fe <- (Al<=0.3, Mg<=1.2, Si<=0.4) [RHS<=0]` | #17914, #17927, #17940, #18043 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17915 `Fe <- (Al<=1.2, Na<=0.2, Si<=0.3) [RHS<=0]` | #17996, #18152 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18113 `Fe <- (Mg<=0.1, Si<=1.2) [RHS<=0]` | #17917, #18090, #18140 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17918 `Fe <- (Mg<=1.2, Na<=0) [RHS<=0]` | #17980, #18036 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17947 `Fe <- (Al<=0.7, Mg<=1.2, Si<=0.1) [RHS<=0]` | #17919, #17930, #17942, #18131 | sbilanciata × 4 |
| RHS=Fe, soglia 0 | #17920 `Fe <- (Mg<=1.2, Si<=0.4, Type<=0) [RHS<=0]` | #17929, #18132 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18088 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #17921, #17925, #17943, #18005, #18020, #18021, #18041, #18054, #18104 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #18092 `Fe <- (ID<=9, Mg<=0.7, Na<=1.1) [RHS<=0]` | #17922, #17950, #18047, #18093, #18095 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #17926 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #17939 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18049 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #17931, #18050, #18051, #18124, #18143 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18155 `Fe <- (Ca<=0, K<=0.5, Si<=0.4) [RHS<=0]` | #17932, #17933, #17963, #17965, #17977, #17985, #18006, #18105, #18111, #18116 | condizione ridondante × 10 |
| RHS=Fe, soglia 0 | #18068 `Fe <- (K<=0.1, Mg<=1.2, Na<=0.4) [RHS<=0]` | #17934, #17935, #17986, #18087 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18151 `Fe <- (Ca<=0, Na<=0.3, Si<=0.4) [RHS<=0]` | #17937 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17938 `Fe <- (Al<=0.2, Ca<=0, Si<=1.2) [RHS<=0]` | #18146 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18056 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #17948, #17988, #18039, #18059, #18069, #18138 | condizione ridondante × 5; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17994 `Fe <- (Al<=0.3, ID<=9, Mg<=1.2) [RHS<=0]` | #17949, #17993, #18026, #18145 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #17951 `Fe <- (Ca<=1, ID<=9, Mg<=0.5) [RHS<=0]` | #17958, #18057, #18127 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18060 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #17954, #18003, #18031, #18115 | condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #18126 `Fe <- (Ca<=2, ID<=8, Si<=0.7, Type<=0) [RHS<=0]` | #17956, #18103, #18122, #18123, #18128, #18173 | sbilanciata × 3; condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18086 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #17957, #17970, #18045 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18048 `Fe <- (ID<=12, K<=0.3, Si<=0.4) [RHS<=0]` | #17959, #17972, #18046 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18144 `Fe <- (Al<=0.5, ID<=9, K<=0.7, Si<=0.7) [RHS<=0]` | #17960, #18024 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18023 `Fe <- (Al<=0.5, ID<=12, Na<=1.2, Si<=0.4) [RHS<=0]` | #17961, #18142 | sbilanciata × 2 |
| RHS=Fe, soglia 0 | #18114 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #17962, #17976, #17978, #17987, #18022, #18107, #18130, #18133, #18134, #18136, #18147, #18148, #18149 | condizione ridondante × 13 |
| RHS=Fe, soglia 0 | #17966 `Fe <- (Al<=0.7, Ca<=1, Na<=0, Si<=1.2) [RHS<=0]` | #17967, #18004, #18099 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18025 `Fe <- (Al<=0.4, ID<=9, Na<=1.2, Si<=0.7) [RHS<=0]` | #17968 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17969 `Fe <- (Ca<=1, ID<=9, Na<=0.8, Si<=1.2) [RHS<=0]` | #17971 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18171 `Fe <- (ID<=12, Na<=0.4, Si<=0.4) [RHS<=0]` | #17973 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17974 `Fe <- (Al<=0.2, Mg<=1.2, Type<=1) [RHS<=0]` | #18019 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #17975 `Fe <- (Ca<=2, ID<=12, Si<=0.1) [RHS<=0]` | #18083 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18034 `Fe <- (Na<=0.4, Si<=0.4, Type<=1) [RHS<=0]` | #17979, #18117 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #18098 `Fe <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0.1) [RHS<=0]` | #17983, #17984, #18033 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #18108 `Fe <- (Al<=0.4, Ca<=1, K<=0.1, Si<=1.2) [RHS<=0]` | #17989, #18013, #18097 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #17990 `Fe <- (ID<=7, Mg<=1.2, Type<=0) [RHS<=0]` | #18081, #18084, #18172 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #17995 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #18014, #18112 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #17998 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #18053 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18001 `Fe <- (Ca<=0, K<=0, Na<=1.2) [RHS<=0]` | #18110, #18154 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18002 `Fe <- (Ca<=0, K<=0.1, Na<=0.4) [RHS<=0]` | #18096 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18011 `Fe <- (Al<=0.7, ID<=1) [RHS<=0]` | #18055, #18080 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #18012 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #18101 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18120 `Fe <- (Ca<=1, ID<=5, Type<=0) [RHS<=0]` | #18027, #18118, #18163 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18121 `Fe <- (Ca<=2, ID<=4, Type<=0) [RHS<=0]` | #18028, #18091, #18119 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18072 `Fe <- (Al<=0.4, ID<=6, Si<=0.7) [RHS<=0]` | #18030 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18082 `Fe <- (Ca<=1, K<=0.1, Na<=0, Type<=3) [RHS<=0]` | #18032 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18161 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #18042, #18044, #18067, #18129, #18135, #18157 | condizione ridondante × 6 |
| RHS=Fe, soglia 0 | #18070 `Fe <- (Al<=0.3, ID<=7, Si<=1.2) [RHS<=0]` | #18077 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18071 `Fe <- (Al<=0.2, ID<=12, Si<=0.5) [RHS<=0]` | #18141 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #18089 `Fe <- (Al<=0, Mg<=1.2) [RHS<=0]` | #18174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18094 `Fe <- (ID<=2, Mg<=1.2, Na<=1.1) [RHS<=0]` | #18162 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #18156 `Fe <- (Ca<=1, K<=0.1, Si<=0.6) [RHS<=0]` | #18109, #18137 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #18169 `Fe <- (ID<=9, Na<=0.4, Si<=0.7) [RHS<=0]` | #18125 | condizione ridondante × 1 |
| RHS=Type, soglia 6 | #18184 `Type <- (Ba<=12) [RHS<=6]` | #18177, #18179, #18181, #18182, #18183 | sbilanciata × 5 |
| RHS=Type, soglia 5 | #18186 `Type <- (K<=1.2, Na<=0.1, Si<=0.2) [RHS<=5]` | #18195, #18197 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 5 | #18188 `Type <- (Al<=0.6, Na<=0.1, Si<=0.2) [RHS<=5]` | #18200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 5 | #18189 `Type <- (Al<=1.2, Na<=0.1, Si<=0.1) [RHS<=5]` | #18194, #18201 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 4 | #18211 `Type <- (Ca<=1, Mg<=0, Na<=0.1, Si<=0.2) [RHS<=4]` | #18213, #18216 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=Type, soglia 2 | #18254 `Type <- (Mg<=0, Na<=0.1, Si<=0.1) [RHS<=2]` | #18285, #18293 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18307 `Type <- (ID<=12, Mg<=0.8, Na<=0.4) [RHS<=1]` | #18350 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18332 `Type <- (ID<=3, K<=1, Na<=0.8) [RHS<=1]` | #18308, #18314, #18335, #18346, #18434, #18454 | sbilanciata × 6 |
| RHS=Type, soglia 1 | #18309 `Type <- (Al<=1, ID<=3, Na<=1.2) [RHS<=1]` | #18409 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18329 `Type <- (ID<=7, K<=1, Na<=0.5) [RHS<=1]` | #18310, #18331, #18344, #18371, #18431, #18443, #18455 | sbilanciata × 5; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18330 `Type <- (ID<=8, K<=1.2, Na<=0.3) [RHS<=1]` | #18311, #18345, #18432, #18446 | sbilanciata × 4 |
| RHS=Type, soglia 1 | #18336 `Type <- (ID<=7, K<=1.2, Na<=0.4) [RHS<=1]` | #18312, #18433 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18340 `Type <- (ID<=2, Si<=1.2) [RHS<=1]` | #18313, #18328, #18421, #18425, #18430 | condizione ridondante × 4; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18317 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #18417 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18318 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #18319 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18327 `Type <- (ID<=3, K<=0.3, Na<=1.2) [RHS<=1]` | #18352, #18357 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18334 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #18378 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18354 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #18337, #18366, #18368, #18394, #18426, #18437 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #18339 `Type <- (Ca<=1, ID<=9, K<=0.3, Na<=0.5) [RHS<=1]` | #18361 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18341 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #18420 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18348 `Type <- (Ca<=2, ID<=12, Mg<=1.2, Na<=0.5) [RHS<=1]` | #18349 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18428 `Type <- (Al<=0.2, Ca<=2, ID<=12, Si<=0.6) [RHS<=1]` | #18351, #18381, #18392, #18418 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #18353 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #18411 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18355 `Type <- (ID<=9, K<=0, Si<=0.4) [RHS<=1]` | #18393, #18396 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18438 `Type <- (Al<=0.7, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #18359, #18367 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18450 `Type <- (ID<=8, Na<=0.6, Si<=0.3) [RHS<=1]` | #18360 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18456 `Type <- (Ca<=1, ID<=12, Mg<=1.2) [RHS<=1]` | #18362, #18423 | sbilanciata × 2 |
| RHS=Type, soglia 1 | #18364 `Type <- (Ca<=2, ID<=1) [RHS<=1]` | #18385, #18406 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #18374 `Type <- (Al<=0.1, ID<=12, K<=0.1, Na<=0.1) [RHS<=1]` | #18390 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18408 `Type <- (Al<=0.1, ID<=5, K<=0) [RHS<=1]` | #18375, #18377, #18388 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #18422 `Type <- (ID<=12, Mg<=0.6) [RHS<=1]` | #18380, #18424 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #18395 `Type <- (Al<=0.1, ID<=12, K<=0.1, Si<=0.6) [RHS<=1]` | #18398 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18419 `Type <- (Al<=0.4, Ca<=1, ID<=12, Na<=0.4) [RHS<=1]` | #18399 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18427 `Type <- (Al<=0.4, Ca<=2, ID<=12, Si<=0.4) [RHS<=1]` | #18403, #18429 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #18410 `Type <- (Al<=0.7, ID<=7, Si<=0.4) [RHS<=1]` | #18439, #18449 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #18414 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #18442 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #18415 `Type <- (Al<=0.5, ID<=8, Si<=0.4) [RHS<=1]` | #18445 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18460 `Type <- (Al<=1.2, ID<=1, Na<=0.7) [RHS<=0]` | #18496, #18626, #18694 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18461 `Type <- (Al<=0.4, ID<=2, Na<=0.4) [RHS<=0]` | #18500 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18463 `Type <- (Al<=0.6, ID<=3, Na<=0.2) [RHS<=0]` | #18478, #18486, #18504, #18600, #18630, #18714, #18740 | condizione ridondante × 4; sbilanciata × 3 |
| RHS=Type, soglia 0 | #18631 `Type <- (ID<=5, K<=0.3, Na<=0.1) [RHS<=0]` | #18464, #18715, #18718, #18741 | sbilanciata × 4 |
| RHS=Type, soglia 0 | #18466 `Type <- (Al<=1.2, ID<=2, Na<=0.2) [RHS<=0]` | #18613, #18633, #18639, #18717, #18743 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #18583 `Type <- (ID<=2, K<=0.4, Mg<=0) [RHS<=0]` | #18471, #18476, #18484, #18501, #18502, #18582, #18729, #18732 | condizione ridondante × 8 |
| RHS=Type, soglia 0 | #18475 `Type <- (Ca<=1, ID<=3, Mg<=0.2, Na<=0.3) [RHS<=0]` | #18483, #18597, #18599 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18477 `Type <- (Ca<=1, ID<=4, Mg<=0, Na<=0.7) [RHS<=0]` | #18485, #18491, #18503, #18508, #18625, #18693 | condizione ridondante × 3; sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18612 `Type <- (ID<=2, Mg<=0, Na<=0.7) [RHS<=0]` | #18492, #18528 | condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18627 `Type <- (ID<=2, K<=0, Na<=1.2) [RHS<=0]` | #18497, #18555, #18580, #18647, #18726, #18728 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18710 `Type <- (Al<=0.8, ID<=2, K<=0) [RHS<=0]` | #18499, #18581, #18727, #18731 | condizione ridondante × 4 |
| RHS=Type, soglia 0 | #18635 `Type <- (Ca<=2, ID<=4, K<=0, Si<=0.2) [RHS<=0]` | #18531, #18657 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18602 `Type <- (Al<=0.6, ID<=3, Mg<=0, Na<=0.7) [RHS<=0]` | #18533 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #18648 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #18579, #18704, #18723 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18638 `Type <- (Ba<=1, ID<=1, Na<=0.7) [RHS<=0]` | #18593, #18596, #18598 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #18594 `Type <- (Al<=0.5, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #18595 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18610 `Type <- (ID<=1, Mg<=1, Na<=0.7) [RHS<=0]` | #18629, #18634, #18656, #18712, #18738 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Type, soglia 0 | #18611 `Type <- (ID<=2, Mg<=0.2, Na<=0.4) [RHS<=0]` | #18628, #18739 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #18716 `Type <- (ID<=4, Na<=0.2, Si<=0.2) [RHS<=0]` | #18650, #18659, #18736 | condizione ridondante × 3 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 16497 | `Ba <- (Na<=1.2) [RHS<=3]` | 1919 |
| 16500 | `Ba <- (K<=1.2) [RHS<=3]` | 2288 |

Copertura: Cov(A→B) = 90.40%, Cov(B→A) = 74.85%; il minimo è 74.85%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 18747 a 9562 regole riduce il termine quadratico di circa **3.8 volte** ((18747/9562)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 5361 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_86_3/soglia_12/rfd_potate_glass_86_3_soglia_12.csv`
