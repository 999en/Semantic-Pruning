# Potatura semantica delle RFD — glass_22_1, soglia di scoperta X=9

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_9_glass.csv`
- Dataset: `glass_22_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 11648 |
| RFD dopo il pruning | 9680 |
| RFD rimosse | 1968 |
| Riduzione | 16.9% |
| Gruppi (RHS, soglia RHS) | 73 |
| Cluster totali | 9680 |
| Cluster con più di una RFD | 428 |
| Cluster da una sola RFD | 9252 |
| RFD con donor set vuoto (non fuse) | 8932 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.45x |

## Lettura del risultato

La riduzione è 16.9% (1968 regole su 11648). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 428 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=Ba, soglia RHS=2. Cluster di 3 regole; rappresentante scelta: #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10076 | `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | 3 | 191 | 0.1318 | 0.0000 | **rappresentante** |
| 10078 | `Ba <- (K<=0.7, Na<=0.9, Si<=0.5) [RHS<=2]` | 3 | 220 | 0.2642 | 0.1318 | sbilanciata (somma distanze 0.2642 contro 0.1318) |
| 10142 | `Ba <- (K<=0.9, Na<=0.7, Si<=0.5, Type<=5) [RHS<=2]` | 4 | 190 | 0.1324 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |

La regola #10142 ha 4 attributi LHS contro 3 di #10076, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.
Le altre regole mostrate a parità di dimensionalità non sono condizioni ridondanti: sono varianti equivalenti e vengono decise dal Criterio 2 (o dal tie-break).

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=K, soglia RHS=0.8. Cluster di 11 regole; rappresentante scelta: #4043 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4043 | `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | 4 | 4 | 1.0000 | 0.0000 | **rappresentante** |
| 4090 | `K <- (Al<=0.4, Ba<=0, ID<=9, Mg<=0.9) [RHS<=0.8]` | 4 | 5 | 2.0000 | 0.2000 | sbilanciata (somma distanze 2.0000 contro 1.0000) |
| 4092 | `K <- (Ba<=0, Ca<=2, ID<=9, Na<=0.8) [RHS<=0.8]` | 4 | 5 | 1.4000 | 0.2000 | sbilanciata (somma distanze 1.4000 contro 1.0000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4043 ha la somma di distanze minima (1.0000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4090 (2.0000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=Na, soglia 0.9 | #51 `Na <- (Al<=0.4, ID<=2, Si<=0.1) [RHS<=0.9]` | #15, #17, #21, #33, #37, #38, #62 | condizione ridondante × 7 |
| RHS=Na, soglia 0.9 | #20 `Na <- (Ca<=2, ID<=4, K<=0.2, Si<=0.1) [RHS<=0.9]` | #25, #44 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.9 | #32 `Na <- (Al<=0.1, ID<=9, Mg<=0.9, Si<=0.1) [RHS<=0.9]` | #43 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.8 | #69 `Na <- (Ca<=2, ID<=2, K<=0.1, Si<=0.1) [RHS<=0.8]` | #64, #79, #91 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Na, soglia 0.8 | #65 `Na <- (Al<=0.2, ID<=4, K<=0.4, Mg<=0.9, Si<=0.1) [RHS<=0.8]` | #67 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Na, soglia 0.7 | #125 `Na <- (Al<=0.1, ID<=4, Si<=0.1) [RHS<=0.7]` | #110, #118 | condizione ridondante × 2 |
| RHS=Na, soglia 0.6 | #143 `Na <- (ID<=2, K<=0, Si<=0.1, Type<=0) [RHS<=0.6]` | #141, #142, #144, #146, #161 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Na, soglia 0.6 | #166 `Na <- (Al<=0, ID<=7, Si<=0.1) [RHS<=0.6]` | #153 | condizione ridondante × 1 |
| RHS=Na, soglia 0.5 | #180 `Na <- (Al<=0, ID<=9, K<=0.9, Mg<=0.1, Si<=0.1) [RHS<=0.5]` | #189, #191 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.9 | #263 `Mg <- (Al<=0, K<=0.1, Na<=0.1, Si<=0.1) [RHS<=0.9]` | #238, #244, #279, #284, #322, #360, #367, #406, #408, #409, #431, #432, #433 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Mg, soglia 0.9 | #247 `Mg <- (Al<=0.6, Ca<=1, K<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #249 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #266 `Mg <- (Al<=0.3, ID<=9, K<=0, Na<=0.1) [RHS<=0.9]` | #292, #309, #318, #327 | condizione ridondante × 4 |
| RHS=Mg, soglia 0.9 | #290 `Mg <- (Al<=0.4, Ca<=1, ID<=4, K<=0.1, Na<=0.4) [RHS<=0.9]` | #308, #316 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #293 `Mg <- (Al<=0.5, Ca<=1, ID<=3, K<=0.1, Na<=0.4) [RHS<=0.9]` | #314, #489 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Mg, soglia 0.9 | #454 `Mg <- (Al<=0.9, Ca<=1, ID<=2, Na<=0.5) [RHS<=0.9]` | #301 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #382 `Mg <- (Al<=0.3, Ca<=1, ID<=9, Na<=0.4, Si<=0.1) [RHS<=0.9]` | #302, #371 | sbilanciata × 2 |
| RHS=Mg, soglia 0.9 | #451 `Mg <- (Ca<=1, ID<=2, Na<=0.2) [RHS<=0.9]` | #307, #380, #480 | condizione ridondante × 3 |
| RHS=Mg, soglia 0.9 | #453 `Mg <- (Al<=0.3, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.9]` | #311 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #312 `Mg <- (Al<=0.9, ID<=2, K<=0.1, Na<=0.7, Si<=0.5) [RHS<=0.9]` | #385 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #390 `Mg <- (Ca<=1, ID<=2, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #313, #386 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.9 | #326 `Mg <- (Al<=0.1, K<=0, Na<=0.4, Si<=0.2, Type<=0) [RHS<=0.9]` | #328 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.9 | #400 `Mg <- (ID<=2, K<=0.1, Na<=0.8, Si<=0.3) [RHS<=0.9]` | #381 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.9 | #476 `Mg <- (Al<=0.2, ID<=2, Na<=0.8, Si<=0.2) [RHS<=0.9]` | #477 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #493 `Mg <- (Ca<=1, ID<=1, K<=0.3, Na<=0.7) [RHS<=0.8]` | #667 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.8 | #514 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.4) [RHS<=0.8]` | #523 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #542 `Mg <- (Fe<=0, ID<=1, Na<=0.7, Si<=0.9) [RHS<=0.8]` | #516, #642 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #543 `Mg <- (Al<=0.1, ID<=5, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.8]` | #521 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.8 | #592 `Mg <- (Ca<=2, ID<=1, Na<=0.9, Si<=0.7) [RHS<=0.8]` | #549, #588, #594, #609, #615, #672 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Mg, soglia 0.8 | #651 `Mg <- (Al<=0.5, ID<=1, K<=0.1, Si<=0.7) [RHS<=0.8]` | #671, #674 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.8 | #668 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.7) [RHS<=0.8]` | #675 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #796 `Mg <- (ID<=1, Na<=0.4, Si<=0.9) [RHS<=0.7]` | #682 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.7 | #712 `Mg <- (Al<=0.4, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.7]` | #799 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #727 `Mg <- (Al<=0.2, ID<=2, Si<=0.1) [RHS<=0.7]` | #761 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #746 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.6) [RHS<=0.7]` | #758, #780 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #750 `Mg <- (Ca<=1, ID<=5, Na<=0.2, Si<=0.1) [RHS<=0.7]` | #785 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #772 `Mg <- (Al<=0.1, Ca<=1, ID<=1, K<=0.1) [RHS<=0.7]` | #773, #793 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Mg, soglia 0.7 | #774 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.6) [RHS<=0.7]` | #783 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.7 | #782 `Mg <- (Al<=0.1, ID<=2, Na<=0.7, Si<=0.7) [RHS<=0.7]` | #784 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.6 | #805 `Mg <- (Al<=0.3, ID<=4, K<=0, Na<=0.3) [RHS<=0.6]` | #828 | condizione ridondante × 1 |
| RHS=Mg, soglia 0.5 | #915 `Mg <- (Al<=0.3, Ca<=1, ID<=5, K<=0.1, Na<=0.1) [RHS<=0.5]` | #916, #927, #928 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Mg, soglia 0.5 | #972 `Mg <- (Ca<=1, ID<=5, Na<=0.1, Si<=0.1) [RHS<=0.5]` | #1021 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.5 | #1009 `Mg <- (Al<=0.1, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.5]` | #1018 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.4 | #1051 `Mg <- (Ca<=2, ID<=1, Na<=0.7, Si<=0.3) [RHS<=0.4]` | #1079 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1159 `Mg <- (Al<=0.1, ID<=4, K<=0.1, Na<=0.2, Si<=0.2) [RHS<=0.3]` | #1127, #1146, #1160 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Mg, soglia 0.3 | #1150 `Mg <- (Al<=0.2, ID<=1, K<=0.1, Si<=0.3) [RHS<=0.3]` | #1154, #1179, #1180 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Mg, soglia 0.3 | #1176 `Mg <- (Al<=0.1, ID<=2, Na<=0.6, Si<=0.3) [RHS<=0.3]` | #1155, #1166 | condizione ridondante × 2 |
| RHS=Mg, soglia 0.2 | #1257 `Mg <- (Al<=0.3, ID<=1, Na<=0.5, Si<=0.3) [RHS<=0.2]` | #1190 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3341 `Si <- (Ca<=0, ID<=2, Na<=0.3) [RHS<=0.9]` | #3096, #3102, #3142, #3146, #3150, #3151, #3152, #3153, #3155, #3159, #3160, #3173, #3176, #3181, #3185, #3186, #3282, #3283, #3287, #3289, #3316, #3320, #3326, #3327 | condizione ridondante × 24 |
| RHS=Si, soglia 0.9 | #3112 `Si <- (Ca<=3, ID<=2, Mg<=0.2, Na<=0.3) [RHS<=0.9]` | #3100, #3123, #3124, #3269 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #3101 `Si <- (Ca<=1, ID<=3, K<=0, Na<=0.3) [RHS<=0.9]` | #3115, #3137, #3148, #3180, #3183, #3192, #3213, #3226 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3294 `Si <- (ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3106, #3107 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3293 `Si <- (ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.9]` | #3125 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3136 `Si <- (Al<=0.1, Ca<=4, ID<=3, K<=0, Mg<=0.3) [RHS<=0.9]` | #3210 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3140 `Si <- (Ba<=0, Ca<=1, Mg<=0, Na<=0.1, Type<=0) [RHS<=0.9]` | #3194, #3205, #3229, #3248, #3291 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3145 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0.2, Mg<=0.4, Na<=0.3) [RHS<=0.9]` | #3149 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3147 `Si <- (Al<=0.8, Ca<=1, ID<=9, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.9]` | #3193, #3278 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Si, soglia 0.9 | #3172 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.7) [RHS<=0.9]` | #3154, #3208, #3209 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Si, soglia 0.9 | #3168 `Si <- (Al<=0.1, Na<=0, Type<=0) [RHS<=0.9]` | #3240, #3250, #3307 | condizione ridondante × 3 |
| RHS=Si, soglia 0.9 | #3178 `Si <- (Al<=0.3, Ca<=1, ID<=8, K<=0, Na<=0.3) [RHS<=0.9]` | #3217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3339 `Si <- (Al<=0.2, Ca<=1, ID<=2, Na<=0.3) [RHS<=0.9]` | #3179, #3218 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3296 `Si <- (ID<=1, K<=0, Na<=0.2) [RHS<=0.9]` | #3184, #3257 | condizione ridondante × 2 |
| RHS=Si, soglia 0.9 | #3204 `Si <- (Ba<=0, Ca<=1, ID<=3, K<=0.1, Na<=0.3) [RHS<=0.9]` | #3270 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3211 `Si <- (Al<=0.2, ID<=4, K<=0.1, Mg<=0.3, Na<=0.4) [RHS<=0.9]` | #3212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.9 | #3264 `Si <- (Al<=0.2, ID<=1, Mg<=0.1, Na<=0.5) [RHS<=0.9]` | #3222 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3235 `Si <- (Ca<=0, K<=0.3, Mg<=0.3, Na<=0.3, Type<=0) [RHS<=0.9]` | #3281 | condizione ridondante × 1 |
| RHS=Si, soglia 0.9 | #3263 `Si <- (Al<=0.2, ID<=1, Mg<=0.4, Na<=0.4) [RHS<=0.9]` | #3340 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3531 `Si <- (ID<=3, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3354, #3366, #3533 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3363 `Si <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.8]` | #3370, #3486, #3560 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3369 `Si <- (Ca<=1, ID<=8, Mg<=0.1, Na<=0.1) [RHS<=0.8]` | #3375 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3371 `Si <- (ID<=8, K<=0.2, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3607, #3610 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3423 `Si <- (Al<=0.1, Ca<=0, ID<=4, K<=0.3, Na<=0.5) [RHS<=0.8]` | #3380, #3381, #3382, #3386, #3424, #3435, #3519, #3613 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #3391 `Si <- (Al<=0.7, Ba<=0, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3453, #3485, #3591 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3403 `Si <- (Ba<=0, ID<=2, Mg<=0.2, Na<=0.2) [RHS<=0.8]` | #3392, #3454, #3456, #3483, #3489, #3563, #3592 | condizione ridondante × 7 |
| RHS=Si, soglia 0.8 | #3394 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3393, #3399, #3530 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3430 `Si <- (Al<=0.1, Ca<=1, ID<=4, K<=0.1, Na<=0.5) [RHS<=0.8]` | #3395, #3465, #3469 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3396 `Si <- (Al<=0.2, Ba<=0, ID<=1, Mg<=0.9, Na<=0.2) [RHS<=0.8]` | #3546, #3600 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3400 `Si <- (Al<=0.2, Ba<=0, ID<=2, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #3559, #3596 | condizione ridondante × 2 |
| RHS=Si, soglia 0.8 | #3404 `Si <- (Ba<=0, ID<=1, Mg<=0.8, Na<=0.2) [RHS<=0.8]` | #3491 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3428 `Si <- (Al<=0.1, Ca<=1, ID<=7, K<=0, Na<=0.3) [RHS<=0.8]` | #3432, #3463, #3466 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.8 | #3499 `Si <- (Al<=0.1, ID<=6, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3429, #3618, #3629 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Si, soglia 0.8 | #3462 `Si <- (Al<=0.1, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3468 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3480 `Si <- (Ba<=0, ID<=4, K<=0.2, Mg<=0.2, Na<=0.3) [RHS<=0.8]` | #3548 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3484 `Si <- (Ba<=0, ID<=4, K<=0.3, Mg<=0, Na<=0.4) [RHS<=0.8]` | #3558 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3496 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.5) [RHS<=0.8]` | #3631 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3501 `Si <- (Al<=0.2, ID<=8, Mg<=0.4, Na<=0.1) [RHS<=0.8]` | #3621 | condizione ridondante × 1 |
| RHS=Si, soglia 0.8 | #3532 `Si <- (ID<=1, Mg<=0.9, Na<=0.1) [RHS<=0.8]` | #3634 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3542 `Si <- (Al<=0.2, Ba<=0, ID<=3, K<=0, Mg<=0.4, Na<=0.6) [RHS<=0.8]` | #3543, #3544, #3561, #3562, #3586, #3587, #3599 | a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Si, soglia 0.8 | #3545 `Si <- (Al<=0.3, Ba<=0, ID<=4, K<=0, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3589 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3550 `Si <- (Al<=0.2, Ba<=0, ID<=8, K<=0.1, Mg<=0.4, Na<=0.3) [RHS<=0.8]` | #3553 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.8 | #3556 `Si <- (Al<=0.2, Ba<=0, ID<=4, K<=0.3, Mg<=0.1, Na<=0.5) [RHS<=0.8]` | #3555, #3597 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3658 `Si <- (Ba<=0, ID<=1, K<=0, Na<=0.2) [RHS<=0.7]` | #3647, #3648, #3650, #3651, #3652, #3666, #3670, #3680, #3702, #3703 | condizione ridondante × 10 |
| RHS=Si, soglia 0.7 | #3671 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0.4, Na<=0.5) [RHS<=0.7]` | #3689 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.7 | #3674 `Si <- (Al<=0.1, Ca<=1, ID<=1, K<=0, Na<=0.7) [RHS<=0.7]` | #3686, #3691, #3692 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Si, soglia 0.7 | #3699 `Si <- (Al<=0.1, Ca<=0, ID<=1, Na<=0.5) [RHS<=0.7]` | #3696 | condizione ridondante × 1 |
| RHS=Si, soglia 0.6 | #3719 `Si <- (ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.6]` | #3725, #3730 | condizione ridondante × 2 |
| RHS=Si, soglia 0.6 | #3756 `Si <- (Al<=0.1, ID<=1, Mg<=0.4, Na<=0.3) [RHS<=0.6]` | #3758 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Si, soglia 0.5 | #3782 `Si <- (Ba<=0, ID<=1, Mg<=0.2, Na<=0.1) [RHS<=0.5]` | #3792 | condizione ridondante × 1 |
| RHS=Si, soglia 0.5 | #3797 `Si <- (Al<=0.1, Ca<=1, ID<=2, K<=0, Na<=0.3) [RHS<=0.5]` | #3817 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3932 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.9]` | #3971 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3933 `K <- (Al<=0.3, Ba<=0, Ca<=2, Na<=0.4, Type<=3) [RHS<=0.9]` | #3934 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #4026 `K <- (Ba<=0, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=0.9]` | #3935 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3980 `K <- (Ca<=1, Mg<=0.9, Na<=0.8) [RHS<=0.9]` | #3936, #3938, #4020 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3947 `K <- (Ba<=0, Si<=0.1, Type<=2) [RHS<=0.9]` | #3937, #3941, #3942, #3943, #3948, #3949, #3950, #3958, #3959, #3961, #3964, #3970, #3983, #3998, #3999, #4000, #4001, #4002, #4003, #4008, #4013, #4014, #4017, #4018, #4019, #4021, #4023, #4029, #4030 | condizione ridondante × 28; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.9 | #3995 `K <- (Ca<=1, Na<=0.9, Type<=0) [RHS<=0.9]` | #3940, #3979, #3985 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3960 `K <- (Al<=0.9, Ca<=1, Mg<=0.9, Si<=0.5) [RHS<=0.9]` | #3946, #4004, #4007, #4010, #4011 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3951 `K <- (Al<=0.4, Ba<=0, Mg<=0.9, Na<=0.9, Type<=3) [RHS<=0.9]` | #3954, #3955, #3974, #3975, #3976, #3990, #3991 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 2; condizione ridondante × 2 |
| RHS=K, soglia 0.9 | #3952 `K <- (Al<=0.8, Ba<=0, Mg<=0.9, Na<=0.9, Type<=1) [RHS<=0.9]` | #3994 | condizione ridondante × 1 |
| RHS=K, soglia 0.9 | #3953 `K <- (Al<=0.8, Ba<=0, Mg<=0.9, Na<=0.6, Type<=3) [RHS<=0.9]` | #3956, #3977, #3989, #3992, #3993 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.9 | #3982 `K <- (Ba<=0, Mg<=0.6, Si<=0.1) [RHS<=0.9]` | #4005, #4012, #4028 | condizione ridondante × 3 |
| RHS=K, soglia 0.9 | #3986 `K <- (Al<=0.7, Ba<=0, Mg<=0.9, Si<=0.9, Type<=3) [RHS<=0.9]` | #3987 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4031 `K <- (Al<=0.5, ID<=3, Na<=0.4) [RHS<=0.8]` | #4032, #4033, #4035, #4037, #4049, #4051, #4055, #4059, #4064, #4065, #4066, #4068, #4069, #4077, #4081, #4085, #4087, #4094, #4096, #4097, #4099, #4100, #4101, #4102, #4103, #4104, #4106, #4110, #4111, #4116, #4126, #4127, #4130, #4131, #4132, #4133, #4134, #4139, #4140, #4141, #4142, #4143, #4154, #4156, #4158, #4164, #4186, #4198, #4201, #4216, #4229, #4233, #4234, #4235, #4238, #4241, #4243, #4244, #4249, #4251, #4254, #4255, #4256, #4259, #4263, #4271, #4272, #4273, #4274, #4275, #4276, #4277, #4278, #4281, #4282 | condizione ridondante × 66; a parità di distanza, si tiene la prima nell'ordine del file × 9 |
| RHS=K, soglia 0.8 | #4034 `K <- (Al<=0.9, Ba<=0, Mg<=0.3, Na<=0.3) [RHS<=0.8]` | #4036, #4039, #4047, #4050, #4052, #4057, #4058, #4063, #4079, #4080, #4083, #4114, #4120, #4122, #4124, #4125, #4145, #4147, #4148, #4152, #4155, #4159, #4160, #4161, #4162, #4189, #4270, #4280 | condizione ridondante × 20; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=K, soglia 0.8 | #4248 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.5) [RHS<=0.8]` | #4040, #4108, #4250 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4043 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Type<=0) [RHS<=0.8]` | #4071, #4090, #4092, #4093, #4136, #4171, #4173, #4211, #4212, #4228 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=K, soglia 0.8 | #4283 `K <- (Ca<=1, ID<=9, Na<=0.8) [RHS<=0.8]` | #4044, #4129, #4144, #4193, #4197, #4257, #4268, #4269, #4284 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4048 `K <- (Al<=0.1, Ba<=0, Ca<=2, Na<=0.9, Type<=3) [RHS<=0.8]` | #4053 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4061 `K <- (Ba<=0, Ca<=2, Mg<=0.4, Na<=0.8) [RHS<=0.8]` | #4192 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4062 `K <- (Ba<=0, Ca<=2, Mg<=0.5, Na<=0.5) [RHS<=0.8]` | #4224 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4082 `K <- (Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.9, Type<=2) [RHS<=0.8]` | #4245 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4086 `K <- (Ba<=0, Ca<=2, ID<=9, Si<=0.8) [RHS<=0.8]` | #4218, #4220, #4246 | condizione ridondante × 3 |
| RHS=K, soglia 0.8 | #4088 `K <- (Ba<=0, Ca<=2, ID<=8, Si<=0.9) [RHS<=0.8]` | #4219 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4089 `K <- (Al<=0.9, Ba<=0, ID<=7, Mg<=0.9) [RHS<=0.8]` | #4091, #4115, #4153, #4225 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4138 `K <- (Al<=0.7, Ca<=1, Mg<=0.5, Si<=0.5) [RHS<=0.8]` | #4095 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4112 `K <- (Al<=0.8, Ba<=0, Mg<=0.9, Na<=0.5, Type<=3) [RHS<=0.8]` | #4113, #4118, #4121, #4182, #4187, #4190, #4226 | a parità di distanza, si tiene la prima nell'ordine del file × 5; sbilanciata × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4117 `K <- (Al<=0.4, Ba<=0, Mg<=0.5, Na<=0.9, Type<=4) [RHS<=0.8]` | #4178, #4179, #4181, #4183 | a parità di distanza, si tiene la prima nell'ordine del file × 3; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4119 `K <- (Al<=0.3, Ba<=0, Mg<=0.9, Na<=0.5, Type<=4) [RHS<=0.8]` | #4188 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4123 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.5, Type<=4) [RHS<=0.8]` | #4191 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4137 `K <- (Ba<=0, Ca<=2, ID<=7, Type<=0) [RHS<=0.8]` | #4151, #4266, #4267 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4150 `K <- (Ca<=1, Mg<=0.9, Si<=0.3) [RHS<=0.8]` | #4166, #4207, #4240, #4261, #4262 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.8 | #4157 `K <- (Al<=0.9, Ba<=0, Mg<=0.5, Na<=0.9, Si<=0.9) [RHS<=0.8]` | #4176 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4194 `K <- (Ca<=1, Mg<=0.9, Na<=0.5) [RHS<=0.8]` | #4168 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4223 `K <- (Ba<=0, Ca<=2, ID<=5) [RHS<=0.8]` | #4172 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4174 `K <- (Ba<=0, Ca<=6, Mg<=0.4, Na<=0.9, Si<=0.5) [RHS<=0.8]` | #4175 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4180 `K <- (Al<=0.9, Ba<=0, Ca<=3, Mg<=0.3, Na<=0.6) [RHS<=0.8]` | #4185 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4184 `K <- (Al<=0.8, Ba<=0, Ca<=6, Mg<=0.3, Na<=0.4) [RHS<=0.8]` | #4227 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4196 `K <- (Ca<=1, Mg<=0.5, Na<=0.8) [RHS<=0.8]` | #4260 | condizione ridondante × 1 |
| RHS=K, soglia 0.8 | #4199 `K <- (Al<=0.9, Ba<=0, Na<=0.1, Si<=0.9, Type<=3) [RHS<=0.8]` | #4200, #4202 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.8 | #4205 `K <- (Al<=0.8, Ba<=0, ID<=4, Si<=0.9) [RHS<=0.8]` | #4279 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.8 | #4217 `K <- (Al<=0.5, Ca<=1, ID<=7) [RHS<=0.8]` | #4210, #4221 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4296 `K <- (Ba<=0, ID<=6, Mg<=0.5, Si<=0.8) [RHS<=0.7]` | #4285, #4286, #4297, #4333, #4334, #4391, #4430, #4456, #4457, #4502, #4506, #4507, #4510, #4511, #4512, #4517, #4523, #4534, #4572, #4602, #4621, #4651, #4652, #4658, #4659, #4711, #4712 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4364 `K <- (Ba<=0, ID<=9, Si<=0.1) [RHS<=0.7]` | #4287, #4288, #4290, #4291, #4292, #4293, #4295, #4298, #4300, #4303, #4304, #4309, #4314, #4321, #4328, #4331, #4336, #4339, #4340, #4341, #4344, #4345, #4346, #4347, #4349, #4350, #4351, #4352, #4355, #4366, #4367, #4368, #4369, #4370, #4371, #4377, #4378, #4379, #4394, #4395, #4397, #4404, #4407, #4411, #4412, #4413, #4414, #4415, #4416, #4417, #4419, #4420, #4424, #4425, #4426, #4427, #4429, #4431, #4432, #4433, #4440, #4445, #4448, #4449, #4458, #4459, #4464, #4465, #4466, #4469, #4470, #4474, #4479, #4482, #4483, #4487, #4491, #4493, #4494, #4495, #4496, #4497, #4500, #4501, #4503, #4504, #4508, #4509, #4513, #4514, #4515, #4516, #4519, #4520, #4521, #4522, #4524, #4525, #4526, #4528, #4529, #4532, #4537, #4538, #4540, #4541, #4543, #4544, #4545, #4553, #4558, #4560, #4561, #4563, #4564, #4566, #4567, #4568, #4569, #4571, #4579, #4586, #4589, #4590, #4598, #4600, #4601, #4603, #4604, #4605, #4615, #4617, #4622, #4623, #4629, #4636, #4637, #4638, #4639, #4641, #4643, #4646, #4647, #4650, #4653, #4654, #4655, #4657, #4661, #4662, #4663, #4664, #4665, #4666, #4673, #4682, #4685, #4686, #4687, #4689, #4690, #4692, #4693, #4697, #4698, #4707, #4713, #4715, #4716, #4721, #4727 | condizione ridondante × 169; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4472 `K <- (Al<=0.1, Ba<=0, Mg<=0.7) [RHS<=0.7]` | #4289 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4648 `K <- (Ca<=2, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4299, #4301, #4434, #4438, #4439, #4478, #4626, #4627, #4630, #4674, #4675, #4679, #4691 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #4302 `K <- (Al<=0.9, Ba<=0, ID<=9, Mg<=0.2, Si<=0.9) [RHS<=0.7]` | #4365 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4305 `K <- (Al<=0.8, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.7]` | #4307, #4317, #4319, #4376, #4380, #4382, #4441, #4442, #4577 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #4306 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Type<=0) [RHS<=0.7]` | #4308, #4354, #4385, #4386, #4462, #4488 | a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.7 | #4383 `K <- (Al<=0.5, Ba<=0, ID<=6, Mg<=0.5) [RHS<=0.7]` | #4316, #4318, #4381, #4578 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=K, soglia 0.7 | #4325 `K <- (Al<=0.4, Ba<=0, Si<=0.1) [RHS<=0.7]` | #4484 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4337 `K <- (Al<=0.8, Ba<=0, ID<=4, Na<=0.9) [RHS<=0.7]` | #4326, #4389, #4444, #4452 | condizione ridondante × 4 |
| RHS=K, soglia 0.7 | #4610 `K <- (Al<=0.2, Ca<=1, Mg<=0.7) [RHS<=0.7]` | #4329, #4699 | condizione ridondante × 2 |
| RHS=K, soglia 0.7 | #4356 `K <- (Ba<=0, Ca<=3, ID<=2, Mg<=0.7) [RHS<=0.7]` | #4387, #4706 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4372 `K <- (Al<=0.7, Ba<=0, Fe<=0, Mg<=0.9, Si<=0.3, Type<=3) [RHS<=0.7]` | #4489 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4384 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.9) [RHS<=0.7]` | #4549 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4388 `K <- (Ba<=0, Ca<=2, ID<=4, Na<=0.8) [RHS<=0.7]` | #4473, #4612, #4616 | condizione ridondante × 3 |
| RHS=K, soglia 0.7 | #4405 `K <- (Al<=0.1, Ca<=2, Na<=0.4, Si<=0.6) [RHS<=0.7]` | #4435, #4678, #4688 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4406 `K <- (Al<=0.1, Ca<=5, Na<=0.4, Si<=0.2) [RHS<=0.7]` | #4437 | condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4408 `K <- (Ba<=0, Fe<=0, ID<=6, Si<=0.2) [RHS<=0.7]` | #4451, #4597 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4548 `K <- (Ca<=1, Mg<=0.9, Si<=0.1) [RHS<=0.7]` | #4421, #4499, #4557, #4559, #4587, #4606, #4640, #4656, #4676, #4702, #4704 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.7 | #4453 `K <- (Al<=0.8, Ba<=0, Fe<=0, ID<=3) [RHS<=0.7]` | #4725, #4726 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4455 `K <- (Al<=0.2, Ba<=0, Mg<=0.9, Na<=0.9, Type<=4) [RHS<=0.7]` | #4581 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4475 `K <- (Al<=0.8, Ca<=3, Na<=0.5, Si<=0.1, Type<=3) [RHS<=0.7]` | #4477, #4480 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.7 | #4485 `K <- (Ba<=0, Na<=0.2, Si<=0.2, Type<=3) [RHS<=0.7]` | #4671 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4562 `K <- (Al<=0.8, Ba<=0, Mg<=0.6, Na<=0.9, Si<=0.3) [RHS<=0.7]` | #4570, #4575, #4660 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.7 | #4565 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.9, Si<=0.9) [RHS<=0.7]` | #4574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4573 `K <- (Ba<=0, Ca<=6, Mg<=0.2, Na<=0.9, Si<=0.5) [RHS<=0.7]` | #4576 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4592 `K <- (Al<=0.4, Ba<=0, Na<=0.8, Si<=0.2, Type<=3) [RHS<=0.7]` | #4591, #4595, #4596 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.7 | #4633 `K <- (Al<=0.2, Ba<=0, Ca<=2, Si<=0.9, Type<=0) [RHS<=0.7]` | #4625 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4738 `K <- (Al<=0.2, ID<=3, Na<=0.4) [RHS<=0.6]` | #4742, #4743, #4746, #4753, #4754, #4755, #4756, #4757, #4758, #4759, #4760, #4761, #4762, #4763, #4764, #4765, #4766, #4768, #4772, #4776, #4777, #4778, #4779, #4796, #4799, #4800, #4801, #4803, #4804, #4806, #4811, #4820, #4822, #4824, #4825, #4828, #4835, #4836, #4841, #4842, #4850, #4851, #4853, #4854, #4855, #4856, #4857, #4858, #4862, #4863, #4864, #4865, #4866, #4870, #4879, #4883, #4886, #4888, #4889, #4890, #4892, #4893, #4895, #4903, #4905, #4906, #4908, #4911, #4912, #4927, #4929, #4930, #4951, #4953, #4954, #4955, #4965, #4966, #4967, #4968, #4969, #4971, #4972, #4973, #4974, #4975, #4976, #4977, #4979, #4980, #4981, #4982, #4983, #4984, #4985, #4987, #4988, #4989, #4991, #4993, #4994, #4995, #4998, #4999, #5004, #5006, #5007, #5008, #5009, #5010, #5014, #5023, #5026, #5027, #5029, #5032, #5036, #5037, #5038, #5039, #5040, #5041, #5042, #5043, #5044, #5045, #5046, #5048, #5049, #5050, #5051, #5052, #5053, #5054, #5055, #5058, #5061, #5062, #5063, #5064, #5066, #5067, #5071, #5074, #5081, #5084, #5090, #5091, #5093, #5094, #5095, #5096, #5098, #5099, #5100, #5101, #5102, #5103, #5105, #5107, #5108, #5118, #5119, #5120, #5121, #5122, #5123, #5124, #5125, #5127, #5129, #5131, #5132, #5134, #5136, #5137, #5139, #5140, #5141, #5142, #5147, #5149, #5150, #5152, #5153, #5154, #5157, #5159, #5173, #5175, #5176, #5177, #5178, #5179, #5180, #5181, #5182, #5183, #5184, #5185, #5186, #5187, #5189, #5190, #5191, #5192, #5193, #5211, #5212, #5213, #5214, #5215, #5216, #5217, #5218, #5231, #5233, #5234, #5241, #5253, #5267, #5268, #5272, #5296, #5297, #5301, #5322, #5326, #5327, #5328, #5331, #5337, #5338, #5339, #5340, #5343, #5344, #5345, #5346, #5347, #5348, #5349, #5356, #5358, #5359, #5360, #5361, #5362, #5363, #5364, #5365, #5366, #5367, #5375, #5384, #5385, #5386, #5387, #5388, #5393, #5397, #5404, #5410, #5412, #5416, #5417, #5419, #5426, #5427, #5431, #5432, #5434, #5435, #5436, #5437, #5438, #5439, #5440, #5441, #5442, #5443, #5444, #5445, #5446, #5452, #5454, #5457, #5458, #5459, #5462, #5463, #5464, #5465, #5466, #5472, #5473, #5476, #5477, #5482, #5484, #5486, #5489, #5491, #5492, #5499 | condizione ridondante × 299; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=K, soglia 0.6 | #4774 `K <- (Al<=0.9, Ba<=0, Mg<=0.2, Na<=0.3) [RHS<=0.6]` | #4747, #4748, #4750, #4751, #4752, #4838, #4885, #4939, #5001, #5087, #5088, #5089, #5092, #5097, #5104, #5144, #5146, #5148, #5172, #5222, #5223, #5224, #5227, #5271, #5286, #5294, #5295, #5335, #5336, #5342 | condizione ridondante × 26; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=K, soglia 0.6 | #4749 `K <- (Al<=0.8, Ba<=0, ID<=9, Mg<=0.1, Si<=0.9) [RHS<=0.6]` | #4887, #5086 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5057 `K <- (Al<=0.1, Ba<=0, Mg<=0.2) [RHS<=0.6]` | #4771, #4792 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5278 `K <- (Ba<=0, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4787, #5030, #5353 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #4788 `K <- (Al<=0.2, Na<=0.2, Si<=0.2) [RHS<=0.6]` | #5264, #5354 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4789 `K <- (Al<=0.2, Na<=0.1, Si<=0.4) [RHS<=0.6]` | #4812 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4793 `K <- (Al<=0.4, Ba<=0, Mg<=0.2, Type<=0) [RHS<=0.6]` | #4918, #5306 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4794 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Type<=1) [RHS<=0.6]` | #4916, #4924 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4917 `K <- (Al<=0.5, Ba<=0, ID<=5, Mg<=0.5) [RHS<=0.6]` | #4807, #5219, #5226, #5230 | condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5034 `K <- (Al<=0.5, Ba<=0, ID<=3) [RHS<=0.6]` | #4830 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5035 `K <- (Al<=0.4, Ba<=0, ID<=4) [RHS<=0.6]` | #4831, #4832, #4833 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #5163 `K <- (Ca<=1, Mg<=0, Si<=0.1) [RHS<=0.6]` | #4861, #5080, #5082, #5195, #5197, #5244, #5269, #5273 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #4882 `K <- (Ba<=1, ID<=1, Si<=0.2) [RHS<=0.6]` | #5276, #5488 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4920 `K <- (Al<=0.3, Ba<=0, ID<=9, Mg<=0.2) [RHS<=0.6]` | #4897, #4922, #5250, #5370, #5371, #5372, #5411, #5415, #5428, #5429, #5430 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.6 | #4914 `K <- (Al<=0.8, Ba<=0, ID<=5, Mg<=0.3) [RHS<=0.6]` | #5011, #5229 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4919 `K <- (Al<=0.4, Ba<=0, ID<=5, Mg<=0.9) [RHS<=0.6]` | #4925, #5168, #5282, #5283, #5291, #5292, #5293, #5341, #5403 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #4921 `K <- (Al<=0.4, Ba<=0, ID<=6, Mg<=0.4) [RHS<=0.6]` | #5225 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #4964 `K <- (Ba<=0, Fe<=0, ID<=4, Si<=0.3) [RHS<=0.6]` | #4931, #5479, #5481 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5083 `K <- (Al<=0.7, Ca<=1, Mg<=0.2, Si<=0.5) [RHS<=0.6]` | #4933, #4934, #4935 | condizione ridondante × 3 |
| RHS=K, soglia 0.6 | #4958 `K <- (Al<=0.3, Ca<=3, Na<=0.2, Si<=0.1) [RHS<=0.6]` | #5059, #5060 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #4963 `K <- (Ba<=0, Fe<=0, ID<=5, Si<=0.2) [RHS<=0.6]` | #5265 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5478 `K <- (Ba<=0, ID<=4, Na<=0.8, Si<=0.9) [RHS<=0.6]` | #5012 | condizione ridondante × 1 |
| RHS=K, soglia 0.6 | #5018 `K <- (Al<=0.9, Ba<=0, Mg<=0.1, Na<=0.8, Type<=0) [RHS<=0.6]` | #5019, #5220, #5221, #5228, #5238, #5304, #5305, #5307 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 4 |
| RHS=K, soglia 0.6 | #5020 `K <- (Al<=0.2, Ba<=0, Mg<=0.4, Na<=0.5, Type<=4) [RHS<=0.6]` | #5022, #5237 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.6 | #5395 `K <- (Al<=0.3, Ca<=1, Mg<=0.2, Na<=0.9) [RHS<=0.6]` | #5021, #5236 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5031 `K <- (Al<=0.2, Na<=0.3, Si<=0.1, Type<=4) [RHS<=0.6]` | #5068, #5352 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=K, soglia 0.6 | #5171 `K <- (Al<=0.8, Ba<=0, Mg<=0.4, Na<=0.9, Si<=0.4) [RHS<=0.6]` | #5205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5174 `K <- (Al<=0.9, Ba<=0, Mg<=0, Na<=0.9, Si<=0.9) [RHS<=0.6]` | #5204 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5203 `K <- (Ba<=0, Ca<=6, Mg<=0, Na<=0.9, Si<=0.5) [RHS<=0.6]` | #5206 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.6 | #5281 `K <- (Al<=0.2, Ca<=1, Mg<=0.2) [RHS<=0.6]` | #5251, #5396 | condizione ridondante × 2 |
| RHS=K, soglia 0.6 | #5263 `K <- (Al<=0.8, Ba<=0, Na<=0.3, Si<=0.2, Type<=3) [RHS<=0.6]` | #5254, #5261 | sbilanciata × 2 |
| RHS=K, soglia 0.6 | #5255 `K <- (Al<=0.2, Ba<=0, Na<=0.1, Si<=0.9, Type<=3) [RHS<=0.6]` | #5262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=K, soglia 0.5 | #5501 `K <- (Al<=0.2, ID<=3, Na<=0.1) [RHS<=0.5]` | #5511, #5513, #5514, #5515, #5517, #5525, #5529, #5532, #5535, #5536, #5539, #5543, #5544, #5545, #5547, #5552, #5557, #5558, #5561, #5566, #5567, #5569, #5578, #5590, #5596, #5597, #5598, #5600, #5621, #5626, #5629, #5630, #5631, #5633, #5634, #5640, #5642, #5647, #5661, #5679, #5680, #5681, #5682, #5685, #5692, #5693, #5697, #5700, #5704, #5705, #5706, #5707, #5710, #5711, #5715, #5716, #5718, #5721, #5723, #5732, #5733, #5737, #5738, #5740 | condizione ridondante × 64 |
| RHS=K, soglia 0.4 | #5768 `K <- (Al<=0.8, ID<=4, Mg<=0, Na<=0.1, Si<=0.5) [RHS<=0.4]` | #5771, #5772, #5780, #5782, #5795, #5820, #5826 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=K, soglia 0.3 | #5945 `K <- (Ca<=1, ID<=9, Mg<=0, Na<=0.1) [RHS<=0.3]` | #5933, #5936, #5937, #5938, #5939, #5947, #5954, #5955, #5956, #5967, #5989, #6012, #6035, #6036, #6037, #6043, #6047, #6048, #6053, #6054, #6055 | condizione ridondante × 18; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=K, soglia 0.2 | #6090 `K <- (Ca<=1, ID<=8, Mg<=0, Na<=0.1) [RHS<=0.2]` | #6069, #6071, #6072, #6073, #6076, #6078, #6092, #6095, #6096, #6098, #6100, #6108, #6110, #6112, #6113, #6114, #6115, #6121, #6125, #6127, #6129, #6132, #6135, #6147, #6148, #6150, #6159, #6167, #6191, #6236, #6237, #6238, #6242, #6245, #6252, #6256, #6268 | condizione ridondante × 31; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=Ba, soglia 3 | #10009 `Ba <- (Type<=9) [RHS<=3]` | #10003, #10005, #10006, #10007 | sbilanciata × 4 |
| RHS=Ba, soglia 2 | #10011 `Ba <- (Al<=0.2, Na<=0.9, Si<=0.1) [RHS<=2]` | #10030 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10013 `Ba <- (Al<=0.1, Na<=0.5, Si<=0.9) [RHS<=2]` | #10104 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10041 `Ba <- (Al<=0, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10014, #10031, #10103, #10182 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10015 `Ba <- (Al<=0.1, Na<=0.8, Si<=0.3) [RHS<=2]` | #10069 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10153 `Ba <- (K<=0.9, Na<=0) [RHS<=2]` | #10016, #10109, #10231 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10203 `Ba <- (Al<=0.1, K<=0.7, Na<=0.9) [RHS<=2]` | #10022, #10124, #10177, #10197, #10223 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10207 `Ba <- (Al<=0.4, K<=0.2, Na<=0.6) [RHS<=2]` | #10023 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10024 `Ba <- (Al<=0.9, Na<=0.4, Type<=0) [RHS<=2]` | #10174 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10025 `Ba <- (Al<=0.1, Na<=0.9, Type<=0) [RHS<=2]` | #10224 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10026 `Ba <- (Al<=0.1, Na<=0.5, Type<=4) [RHS<=2]` | #10205 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10027 `Ba <- (Al<=0, Na<=0.9, Type<=4) [RHS<=2]` | #10120, #10225 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10033 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.5, Si<=0.9) [RHS<=2]` | #10212 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10034 `Ba <- (Ca<=3, Mg<=0.7, Na<=0.9, Si<=0.9) [RHS<=2]` | #10036, #10167 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10039 `Ba <- (Ca<=1, K<=0.8, Na<=0.9, Si<=0.3) [RHS<=2]` | #10035, #10107 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10038 `Ba <- (Al<=0.1, Ca<=1, Si<=0.7) [RHS<=2]` | #10129 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10186 `Ba <- (Al<=0.2, Ca<=1, Si<=0.9, Type<=4) [RHS<=2]` | #10042, #10082, #10125, #10172 | condizione ridondante × 2; sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10045 `Ba <- (Al<=0.4, K<=0.7, Na<=0.9, Si<=0.9, Type<=4) [RHS<=2]` | #10046 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10154 `Ba <- (K<=0.2, Na<=0.2) [RHS<=2]` | #10047 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10048 `Ba <- (K<=0.1, Na<=0.9, Type<=2) [RHS<=2]` | #10059, #10158, #10173, #10201 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10159 `Ba <- (K<=0.5, Mg<=0.9, Na<=0.6) [RHS<=2]` | #10049, #10094, #10211, #10214 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10150 `Ba <- (K<=0.8, Si<=0.1, Type<=3) [RHS<=2]` | #10051 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10245 `Ba <- (K<=0.6, Si<=0.2) [RHS<=2]` | #10052, #10151 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10053 `Ba <- (Mg<=0.9, Na<=0.1, Type<=4) [RHS<=2]` | #10116, #10143 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10054 `Ba <- (Al<=0.3, Ca<=2, Na<=0.8, Si<=0.5) [RHS<=2]` | #10126 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10057 `Ba <- (Al<=0.4, Ca<=2, Na<=0.7, Si<=0.5) [RHS<=2]` | #10085, #10133 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10131 `Ba <- (Al<=0.2, K<=0.8, Na<=0.8, Si<=0.7) [RHS<=2]` | #10058, #10128, #10130 | sbilanciata × 3 |
| RHS=Ba, soglia 2 | #10135 `Ba <- (K<=0, Mg<=0.9) [RHS<=2]` | #10060 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10119 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0.9) [RHS<=2]` | #10061, #10062, #10095, #10146, #10147, #10165, #10168, #10175, #10195, #10196, #10213, #10226, #10248 | condizione ridondante × 8; sbilanciata × 5 |
| RHS=Ba, soglia 2 | #10063 `Ba <- (Al<=0, Mg<=0.9, Type<=1) [RHS<=2]` | #10222 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10113 `Ba <- (Ca<=3, Mg<=0.9, Si<=0.2) [RHS<=2]` | #10068, #10220 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10070 `Ba <- (Al<=0.3, Ca<=1, K<=0.9, Na<=0.9, Si<=0.5) [RHS<=2]` | #10086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10071 `Ba <- (Al<=0.4, Ca<=1, K<=0.9, Na<=0.9, Si<=0.3) [RHS<=2]` | #10087 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10221 `Ba <- (K<=0.4, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10073, #10090, #10192, #10193, #10249 | condizione ridondante × 5 |
| RHS=Ba, soglia 2 | #10246 `Ba <- (Ca<=1, K<=0.1) [RHS<=2]` | #10074 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10075 `Ba <- (K<=0.9, Na<=0.4, Si<=0.5) [RHS<=2]` | #10233 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10076 `Ba <- (K<=0.8, Na<=0.7, Si<=0.5) [RHS<=2]` | #10078, #10142 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10077 `Ba <- (K<=0.8, Na<=0.8, Si<=0.3) [RHS<=2]` | #10140 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10244 `Ba <- (K<=0.1, Si<=0.9) [RHS<=2]` | #10079, #10236 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10080 `Ba <- (K<=0.9, Na<=0.9, Si<=0) [RHS<=2]` | #10111 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10185 `Ba <- (Al<=0.5, Ca<=2, Si<=0.9, Type<=3) [RHS<=2]` | #10081 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10190 `Ba <- (Ca<=2, Na<=0.6, Si<=0.9, Type<=4) [RHS<=2]` | #10084 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10171 `Ba <- (Al<=0.2, Ca<=3, K<=0.6, Si<=0.9) [RHS<=2]` | #10088, #10100 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 2 | #10183 `Ba <- (Al<=0.3, Ca<=2, Si<=0.3, Type<=4) [RHS<=2]` | #10089 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10092 `Ba <- (Al<=0.2, Ca<=4, Mg<=0.9, Si<=0.3) [RHS<=2]` | #10210, #10228 | sbilanciata × 2 |
| RHS=Ba, soglia 2 | #10152 `Ba <- (K<=0.4, Si<=0.9, Type<=4) [RHS<=2]` | #10102, #10137, #10139 | condizione ridondante × 3 |
| RHS=Ba, soglia 2 | #10105 `Ba <- (Al<=0.4, K<=0.8, Si<=0.1, Type<=4) [RHS<=2]` | #10106 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10108 `Ba <- (Na<=0.1, Si<=0.4, Type<=4) [RHS<=2]` | #10229 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10114 `Ba <- (Ca<=2, Mg<=0.9, Si<=0.9) [RHS<=2]` | #10217 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10117 `Ba <- (Al<=0.2, Mg<=0.7, Na<=0.6) [RHS<=2]` | #10118 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10122 `Ba <- (Al<=0.9, Ca<=2, Na<=0.6, Type<=0) [RHS<=2]` | #10194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10204 `Ba <- (Al<=0.2, K<=0.5, Na<=0.6) [RHS<=2]` | #10123, #10170 | condizione ridondante × 2 |
| RHS=Ba, soglia 2 | #10134 `Ba <- (Al<=0.2, Ca<=2, Na<=0.4) [RHS<=2]` | #10202 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10136 `Ba <- (K<=0.9, Na<=0.9, Si<=0.9, Type<=3) [RHS<=2]` | #10189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10144 `Ba <- (Ca<=3, Mg<=0.9, Na<=0.2) [RHS<=2]` | #10157 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10145 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.4) [RHS<=2]` | #10166 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10160 `Ba <- (Al<=0.9, ID<=9, Si<=0.9) [RHS<=2]` | #10247 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10169 `Ba <- (Al<=0.2, K<=0.1, Mg<=0.9) [RHS<=2]` | #10178 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10180 `Ba <- (Al<=0.5, Ca<=3, Si<=0.1, Type<=3) [RHS<=2]` | #10184 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10242 `Ba <- (Al<=0, Na<=0.6) [RHS<=2]` | #10198 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10206 `Ba <- (Al<=0.4, K<=0.1, Na<=0.9) [RHS<=2]` | #10200 | condizione ridondante × 1 |
| RHS=Ba, soglia 2 | #10209 `Ba <- (Al<=0.2, Mg<=0.7, Si<=0.9, Type<=1) [RHS<=2]` | #10227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 2 | #10243 `Ba <- (K<=0.4, Si<=0.4) [RHS<=2]` | #10237 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10254 `Ba <- (Al<=0.8, ID<=1, Na<=0.6) [RHS<=1]` | #10577 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10578 `Ba <- (ID<=3, K<=0.6, Na<=0.6) [RHS<=1]` | #10255, #10486, #10496, #10681, #10682 | sbilanciata × 2; condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10607 `Ba <- (Ca<=1, Na<=0.6, Si<=0.9, Type<=0) [RHS<=1]` | #10256, #10289, #10290 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10533 `Ba <- (Al<=0.1, Ca<=1, Mg<=0.5, Type<=4) [RHS<=1]` | #10257, #10272, #10273, #10292 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10319 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.6) [RHS<=1]` | #10258, #10553 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10266 `Ba <- (Al<=0, Na<=0.4, Si<=0.5) [RHS<=1]` | #10410, #10448, #10489, #10492, #10505, #10510, #10596 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10268 `Ba <- (Ca<=1, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #10487, #10522, #10658 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10269 `Ba <- (Ca<=2, ID<=9, Mg<=0.9, Na<=0.2) [RHS<=1]` | #10495 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10310 `Ba <- (K<=0.5, Na<=0.6, Type<=0) [RHS<=1]` | #10270, #10280, #10518, #10562, #10567 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10274 `Ba <- (Al<=0.7, Na<=0, Type<=0) [RHS<=1]` | #10307, #10598 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10379 `Ba <- (Al<=0.1, Mg<=0.9, Type<=0) [RHS<=1]` | #10276, #10277, #10625 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10569 `Ba <- (Ca<=1, K<=0.7, Na<=0.4, Type<=0) [RHS<=1]` | #10278, #10528 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10336 `Ba <- (Ca<=2, K<=0.1, Type<=0) [RHS<=1]` | #10279, #10309, #10597, #10630, #10632 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10281 `Ba <- (ID<=9, K<=0.9, Mg<=0.3, Si<=0.2) [RHS<=1]` | #10641 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10282 `Ba <- (Ca<=2, Mg<=0.9, Na<=0.5, Si<=0.3) [RHS<=1]` | #10659 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10284 `Ba <- (Ca<=1, Mg<=0.9, Na<=0.8, Si<=0.4) [RHS<=1]` | #10391, #10440 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10285 `Ba <- (Ca<=2, Mg<=0.9, Na<=0.9, Si<=0.1) [RHS<=1]` | #10330 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10288 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.8, Si<=0.9) [RHS<=1]` | #10393, #10444 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10291 `Ba <- (Al<=0.8, Ca<=3, Mg<=0.9, Si<=0.1, Type<=1) [RHS<=1]` | #10688 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10293 `Ba <- (Ca<=2, K<=0.9, Na<=0.4, Si<=0.4) [RHS<=1]` | #10503 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10294 `Ba <- (Ca<=1, K<=0.8, Na<=0.6, Si<=0.3) [RHS<=1]` | #10473, #10612 | condizione ridondante × 1; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10296 `Ba <- (Ca<=2, K<=0.3, Na<=0.7, Si<=0.2) [RHS<=1]` | #10506 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10509 `Ba <- (Al<=0.7, K<=0.8, Na<=0.5, Si<=0.4) [RHS<=1]` | #10297, #10304, #10306, #10472 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10494 `Ba <- (ID<=9, K<=0.4, Si<=0.9) [RHS<=1]` | #10302, #10621, #10653 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10547 `Ba <- (K<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10303, #10382, #10450, #10687 | condizione ridondante × 4 |
| RHS=Ba, soglia 1 | #10511 `Ba <- (Al<=0.9, K<=0.8, Na<=0.6, Si<=0.2) [RHS<=1]` | #10305 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10308 `Ba <- (K<=0.7, Na<=0.2, Type<=0) [RHS<=1]` | #10388, #10527, #10561, #10606, #10622 | condizione ridondante × 5 |
| RHS=Ba, soglia 1 | #10680 `Ba <- (Ca<=2, ID<=2, Na<=0.6) [RHS<=1]` | #10311 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10312 `Ba <- (Al<=0.5, ID<=9, Mg<=0.9, Na<=0.5) [RHS<=1]` | #10466 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10313 `Ba <- (Al<=0.4, ID<=9, Mg<=0.9, Na<=0.6) [RHS<=1]` | #10468, #10475 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10575 `Ba <- (ID<=4, K<=0.9, Na<=0.4) [RHS<=1]` | #10314, #10326, #10457, #10459, #10461, #10683 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10315 `Ba <- (Al<=0.7, ID<=9, Mg<=0.9, Na<=0.4) [RHS<=1]` | #10316 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10317 `Ba <- (Ca<=1, K<=0.3, Mg<=0.7, Na<=0.4) [RHS<=1]` | #10529 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10318 `Ba <- (Ca<=1, K<=0.5, Mg<=0.1, Na<=0.6) [RHS<=1]` | #10646 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10365 `Ba <- (Ca<=1, ID<=9, Na<=0.8, Si<=0.9) [RHS<=1]` | #10322, #10361, #10412 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10642 `Ba <- (Ca<=1, ID<=7, Mg<=0.3, Si<=0.9) [RHS<=1]` | #10323, #10546 | condizione ridondante × 2 |
| RHS=Ba, soglia 1 | #10563 `Ba <- (ID<=8, K<=0.1, Mg<=0.9) [RHS<=1]` | #10324, #10456, #10603 | condizione ridondante × 2; sbilanciata × 1 |
| RHS=Ba, soglia 1 | #10325 `Ba <- (Al<=0.1, ID<=4, Na<=0.9, Type<=0) [RHS<=1]` | #10460, #10520 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 1 | #10452 `Ba <- (Al<=0.6, ID<=9, K<=0) [RHS<=1]` | #10328, #10604, #10657, #10675 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10334 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #10329, #10618 | sbilanciata × 2 |
| RHS=Ba, soglia 1 | #10484 `Ba <- (Al<=0.7, Mg<=0.7, Na<=0) [RHS<=1]` | #10331, #10454, #10524, #10568 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10332 `Ba <- (Al<=0.9, K<=0.9, Mg<=0.7, Na<=0.4, Si<=0.5) [RHS<=1]` | #10333 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10338 `Ba <- (Ca<=3, K<=0, Type<=0) [RHS<=1]` | #10631 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10339 `Ba <- (Al<=0.7, Ca<=3, Na<=0.2, Si<=0.4) [RHS<=1]` | #10341 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10343 `Ba <- (Al<=0.4, Ca<=3, Na<=0.6, Si<=0.1) [RHS<=1]` | #10426 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10512 `Ba <- (Al<=0, Ca<=1, Na<=0.4) [RHS<=1]` | #10345, #10581, #10616, #10626 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10623 `Ba <- (Al<=0.4, Mg<=0.9, Na<=0.6, Type<=0) [RHS<=1]` | #10355 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10636 `Ba <- (Al<=0.3, Mg<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10356, #10446, #10629 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10634 `Ba <- (Al<=0.4, Mg<=0.9, Si<=0.5, Type<=0) [RHS<=1]` | #10357 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10386 `Ba <- (Al<=0.7, Na<=0.4, Si<=0.3, Type<=0) [RHS<=1]` | #10360 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10362 `Ba <- (Ca<=2, ID<=2, Na<=0.8, Si<=0.9) [RHS<=1]` | #10462 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10463 `Ba <- (Al<=0.7, ID<=9, Na<=0.5, Si<=0.8) [RHS<=1]` | #10363, #10470, #10480, #10502 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10364 `Ba <- (Ca<=2, ID<=7, Na<=0.8, Si<=0.3) [RHS<=1]` | #10469, #10471, #10501 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10366 `Ba <- (Ca<=2, ID<=4, Na<=0.5, Si<=0.9) [RHS<=1]` | #10464 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10367 `Ba <- (Ca<=2, ID<=9, Na<=0.4, Si<=0.9) [RHS<=1]` | #10465, #10500 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10519 `Ba <- (K<=0.3, Na<=0.9, Si<=0.9, Type<=0) [RHS<=1]` | #10372, #10373, #10375 | condizione ridondante × 3 |
| RHS=Ba, soglia 1 | #10387 `Ba <- (Al<=0.8, Na<=0.6, Si<=0.1, Type<=0) [RHS<=1]` | #10374 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10376 `Ba <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=1]` | #10493 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10400 `Ba <- (Al<=0.6, Ca<=1, K<=0.8, Na<=0.6, Si<=0.4) [RHS<=1]` | #10401, #10404, #10427, #10543 | sbilanciata × 3; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10406 `Ba <- (Al<=0.2, K<=0.4, Mg<=0.9, Si<=0.2) [RHS<=1]` | #10443, #10670 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10491 `Ba <- (Al<=0.9, K<=0, Si<=0.1) [RHS<=1]` | #10407, #10591, #10677 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10408 `Ba <- (Al<=0.9, K<=0.3, Mg<=0.2, Si<=0.1) [RHS<=1]` | #10633 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10411 `Ba <- (Al<=0.1, ID<=9, Mg<=0.9) [RHS<=1]` | #10521 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10605 `Ba <- (Ca<=2, Na<=0.6, Si<=0.1, Type<=4) [RHS<=1]` | #10425 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10589 `Ba <- (Al<=0.3, Ca<=1, K<=0.3, Si<=0.2) [RHS<=1]` | #10432 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10564 `Ba <- (Al<=0, Ca<=1, Mg<=0.8) [RHS<=1]` | #10441, #10442, #10532, #10637, #10644, #10672 | condizione ridondante × 6 |
| RHS=Ba, soglia 1 | #10483 `Ba <- (Ca<=0, Mg<=0.9, Si<=0.9) [RHS<=1]` | #10643 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10580 `Ba <- (ID<=9, K<=0.5, Na<=0.6) [RHS<=1]` | #10523 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10530 `Ba <- (Ca<=1, Mg<=0.3, Na<=0.4, Type<=4) [RHS<=1]` | #10552 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10531 `Ba <- (Ca<=1, Mg<=0.7, Na<=0.1, Type<=4) [RHS<=1]` | #10551 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10557 `Ba <- (Al<=0.6, ID<=9, Si<=0.3) [RHS<=1]` | #10560 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10558 `Ba <- (Al<=0.4, ID<=6, Si<=0.9) [RHS<=1]` | #10654 | condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10579 `Ba <- (ID<=9, K<=0.1, Na<=0.9) [RHS<=1]` | #10602, #10656 | sbilanciata × 1; condizione ridondante × 1 |
| RHS=Ba, soglia 1 | #10609 `Ba <- (Ca<=1, Na<=0.6, Si<=0.4, Type<=3) [RHS<=1]` | #10611 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10652 `Ba <- (Al<=0.7, ID<=9, K<=0.9, Si<=0.8) [RHS<=1]` | #10655 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10660 `Ba <- (Al<=0.6, Ca<=3, Mg<=0.9, Na<=0.7, Si<=0.2) [RHS<=1]` | #10661 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 1 | #10686 `Ba <- (Al<=0.8, K<=0.9, Mg<=0.3, Si<=0.9, Type<=0) [RHS<=1]` | #10685, #10689 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10806 `Ba <- (Ca<=2, ID<=2, Na<=0.2, Si<=0.1) [RHS<=0]` | #10694, #10695, #10708, #10757, #10765, #10767, #10770, #10802, #10812, #10848, #10859, #10863, #10913, #10914, #10915, #10918, #10928 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=Ba, soglia 0 | #10839 `Ba <- (Al<=0.1, K<=0.3, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10696, #10752, #10753, #10754, #10755, #10764, #10766, #10768, #10769, #10798, #10799, #10800, #10801, #10846, #10847, #10849, #10903, #10907, #10916, #10926 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10706 `Ba <- (Al<=0.2, Ca<=1, Na<=0, Type<=0) [RHS<=0]` | #10738 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10773 `Ba <- (Al<=0, Ca<=1, K<=0.3, Na<=0.9) [RHS<=0]` | #10707, #10807, #10809, #10817, #10821 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Ba, soglia 0 | #10710 `Ba <- (Al<=0, K<=0.3, Na<=0.9, Si<=0.4) [RHS<=0]` | #10837, #10838 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Ba, soglia 0 | #10897 `Ba <- (Al<=0.1, ID<=8, K<=0) [RHS<=0]` | #10712, #10713, #10716, #10718, #10720, #10721, #10727, #10730, #10733, #10751, #10758, #10761, #10762, #10775, #10780, #10781, #10782, #10784, #10785, #10790, #10803, #10818, #10819, #10836, #10840, #10853, #10862, #10890, #10904, #10929, #10933 | condizione ridondante × 31 |
| RHS=Ba, soglia 0 | #10843 `Ba <- (Al<=0.2, Ca<=1, Mg<=0.7, Na<=0) [RHS<=0]` | #10845, #10901, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Ba, soglia 0 | #10880 `Ba <- (Al<=0.1, Mg<=0.7, Na<=0, Si<=0.6) [RHS<=0]` | #10881, #10900 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 1 | #10934 `Fe <- (Mg<=0.9) [RHS<=1]` | #10936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 1 | #10943 `Fe <- (Type<=9) [RHS<=1]` | #10935, #10937, #10938, #10939, #10940, #10941 | sbilanciata × 6 |
| RHS=Fe, soglia 0 | #10945 `Fe <- (Al<=0.2, ID<=9, Na<=0.9) [RHS<=0]` | #11038 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11034 `Fe <- (Al<=0.4, ID<=4) [RHS<=0]` | #10946, #10989, #11019, #11039, #11051, #11076, #11077, #11108 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #11033 `Fe <- (Al<=0.5, ID<=3) [RHS<=0]` | #10947, #10990, #11040, #11089 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10948 `Fe <- (Al<=0.8, ID<=5, Na<=0.3) [RHS<=0]` | #10949, #11109, #11156, #11162 | sbilanciata × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Fe, soglia 0 | #10951 `Fe <- (Al<=0.8, Na<=0.3, Si<=0.4) [RHS<=0]` | #10956 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10952 `Fe <- (Al<=0.9, Na<=0.3, Si<=0.3) [RHS<=0]` | #11055 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10982 `Fe <- (Al<=0.4, Mg<=0.7, Si<=0.4) [RHS<=0]` | #10954, #10957, #10968, #10975, #10983, #10999, #11011, #11044, #11061, #11114, #11139 | sbilanciata × 7; condizione ridondante × 4 |
| RHS=Fe, soglia 0 | #10976 `Fe <- (Al<=0.4, Ca<=1, Si<=0.2) [RHS<=0]` | #10955, #10969, #10984 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10958 `Fe <- (Mg<=0.1, Na<=0.9) [RHS<=0]` | #11099, #11118, #11140 | a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 1 |
| RHS=Fe, soglia 0 | #10959 `Fe <- (Mg<=0.9, Na<=0) [RHS<=0]` | #11000, #11001, #11013, #11029, #11054, #11096, #11106 | condizione ridondante × 7 |
| RHS=Fe, soglia 0 | #10985 `Fe <- (Al<=0.7, Mg<=0.9, Si<=0.1) [RHS<=0]` | #10960, #10971, #10977 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #10961 `Fe <- (Mg<=0.9, Si<=0.4, Type<=0) [RHS<=0]` | #11004, #11062, #11136 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11097 `Fe <- (Al<=0.2, Mg<=0.5) [RHS<=0]` | #10962, #10966, #10981, #11030, #11042, #11043, #11059, #11068, #11111 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #11100 `Fe <- (ID<=9, Mg<=0.7, Na<=0.9) [RHS<=0]` | #10963, #10987, #10988, #11063, #11071, #11102 | condizione ridondante × 4; sbilanciata × 2 |
| RHS=Fe, soglia 0 | #10964 `Fe <- (ID<=1, Na<=0.4) [RHS<=0]` | #11035 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #10967 `Fe <- (Al<=0.2, Si<=0.5, Type<=2) [RHS<=0]` | #10974 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11167 `Fe <- (Al<=0.2, Type<=0) [RHS<=0]` | #10970 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #10978 `Fe <- (Ca<=1, K<=0.1, Na<=0.4, Si<=0.7) [RHS<=0]` | #11015, #11049 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11070 `Fe <- (K<=0.1, Mg<=0.5) [RHS<=0]` | #10986, #11073, #11079, #11104, #11113, #11115, #11116, #11138, #11151 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #11074 `Fe <- (K<=0.3, Si<=0.4, Type<=1) [RHS<=0]` | #10991, #11120 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11095 `Fe <- (ID<=9, Mg<=0.5, Si<=0.6) [RHS<=0]` | #10993, #10994, #11005, #11110, #11127, #11128, #11130, #11132, #11165 | condizione ridondante × 9 |
| RHS=Fe, soglia 0 | #11093 `Fe <- (ID<=8, Mg<=0.5, Si<=0.9) [RHS<=0]` | #10995, #11002, #11003, #11131, #11164 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #10996 `Fe <- (Al<=0.5, ID<=9, Si<=0.7, Type<=0) [RHS<=0]` | #11045, #11129, #11141 | sbilanciata × 3 |
| RHS=Fe, soglia 0 | #11160 `Fe <- (ID<=9, Na<=0.3, Si<=0.9) [RHS<=0]` | #11006, #11163 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11007 `Fe <- (Al<=0.2, Mg<=0.9, Type<=1) [RHS<=0]` | #11041 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11008 `Fe <- (Ca<=2, ID<=9, Si<=0.1) [RHS<=0]` | #11092 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11119 `Fe <- (Mg<=0.5, Si<=0.4) [RHS<=0]` | #11009, #11016, #11134, #11137, #11144 | condizione ridondante × 5 |
| RHS=Fe, soglia 0 | #11012 `Fe <- (Al<=0.7, Na<=0.5, Si<=0.4, Type<=1) [RHS<=0]` | #11122 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11017 `Fe <- (ID<=7, Mg<=0.9, Type<=0) [RHS<=0]` | #11091 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11018 `Fe <- (Al<=0.3, ID<=9, Mg<=0.9) [RHS<=0]` | #11046 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11021 `Fe <- (Al<=0.5, ID<=9, Mg<=0.5) [RHS<=0]` | #11020, #11037, #11094, #11117 | sbilanciata × 2; condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11024 `Fe <- (K<=0.6, Na<=0.2, Si<=0.3) [RHS<=0]` | #11147 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11026 `Fe <- (K<=0.1, Na<=0.5, Si<=0.3) [RHS<=0]` | #11067 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11027 `Fe <- (K<=0.6, Na<=0.3, Si<=0.2) [RHS<=0]` | #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11036 `Fe <- (Al<=0.3, ID<=5) [RHS<=0]` | #11082, #11084 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11088 `Fe <- (ID<=5, Mg<=0.5) [RHS<=0]` | #11047, #11048, #11123, #11124, #11125, #11126, #11155, #11157 | condizione ridondante × 8 |
| RHS=Fe, soglia 0 | #11058 `Fe <- (Al<=0, Ca<=1) [RHS<=0]` | #11098, #11153, #11166 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Fe, soglia 0 | #11159 `Fe <- (K<=0, Si<=0.8) [RHS<=0]` | #11060, #11133, #11149 | condizione ridondante × 3 |
| RHS=Fe, soglia 0 | #11075 `Fe <- (ID<=9, K<=0.1) [RHS<=0]` | #11064, #11066 | condizione ridondante × 2 |
| RHS=Fe, soglia 0 | #11065 `Fe <- (ID<=8, K<=0.3, Si<=0.7) [RHS<=0]` | #11142 | condizione ridondante × 1 |
| RHS=Fe, soglia 0 | #11069 `Fe <- (Ca<=2, ID<=1) [RHS<=0]` | #11090 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11085 `Fe <- (Al<=0.4, ID<=9, Si<=0.2) [RHS<=0]` | #11086 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Fe, soglia 0 | #11101 `Fe <- (ID<=2, Mg<=0.9, Na<=0.9) [RHS<=0]` | #11154 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 6 | #11176 `Type <- (Ba<=9) [RHS<=6]` | #11169, #11171, #11174, #11175 | sbilanciata × 4 |
| RHS=Type, soglia 5 | #11178 `Type <- (K<=0.9, Na<=0.1, Si<=0.2) [RHS<=5]` | #11180, #11187, #11189, #11192 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 5 | #11181 `Type <- (Al<=0.9, Na<=0.1, Si<=0.1) [RHS<=5]` | #11186, #11193 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 2 | #11286 `Type <- (Al<=0, Mg<=0.1, Si<=0.2) [RHS<=2]` | #11227, #11239, #11252, #11253, #11254, #11269, #11275, #11277, #11287 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 2 | #11231 `Type <- (Al<=0, Ca<=3, Na<=0.1, Si<=0.1) [RHS<=2]` | #11230, #11236, #11242, #11276, #11279, #11280 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11301 `Type <- (Al<=0.9, ID<=7, Na<=0.5) [RHS<=1]` | #11294, #11295, #11302, #11312, #11313, #11314, #11325, #11326, #11348, #11386, #11387, #11388, #11398, #11401, #11408 | sbilanciata × 9; a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11296 `Type <- (ID<=3, Mg<=0.8, Na<=0.6) [RHS<=1]` | #11331, #11369, #11407 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=Type, soglia 1 | #11357 `Type <- (ID<=3, K<=0.1) [RHS<=1]` | #11297, #11310, #11315, #11327, #11335, #11389 | condizione ridondante × 6 |
| RHS=Type, soglia 1 | #11298 `Type <- (Al<=0.2, ID<=8, Na<=0.6) [RHS<=1]` | #11349, #11375, #11395 | condizione ridondante × 3 |
| RHS=Type, soglia 1 | #11300 `Type <- (Al<=0.1, ID<=9, Na<=0.6) [RHS<=1]` | #11396 | condizione ridondante × 1 |
| RHS=Type, soglia 1 | #11309 `Type <- (Al<=0.1, Ca<=1, ID<=9) [RHS<=1]` | #11350, #11376 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11311 `Type <- (ID<=2, K<=0.9, Na<=0.9) [RHS<=1]` | #11324, #11385 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11317 `Type <- (ID<=9, K<=0, Na<=0.5) [RHS<=1]` | #11334 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 1 | #11333 `Type <- (ID<=7, K<=0.2, Si<=0.4) [RHS<=1]` | #11318, #11344, #11346, #11362, #11370, #11373, #11383, #11392, #11394, #11404, #11405 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2; sbilanciata × 2 |
| RHS=Type, soglia 1 | #11319 `Type <- (Ba<=1, ID<=1) [RHS<=1]` | #11342, #11378 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11321 `Type <- (Ca<=1, ID<=9, K<=0.3, Na<=0.5) [RHS<=1]` | #11338, #11339, #11384, #11399, #11400 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 1 | #11372 `Type <- (Al<=0.2, ID<=9, Si<=0.6) [RHS<=1]` | #11330, #11354, #11377, #11397 | condizione ridondante × 4 |
| RHS=Type, soglia 1 | #11332 `Type <- (ID<=7, K<=0.3, Si<=0.1) [RHS<=1]` | #11371, #11374 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=Type, soglia 1 | #11337 `Type <- (Ca<=2, ID<=9, Na<=0.2, Si<=0.8) [RHS<=1]` | #11345, #11393 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=Type, soglia 1 | #11380 `Type <- (ID<=9, Mg<=0.6) [RHS<=1]` | #11340, #11410 | condizione ridondante × 2 |
| RHS=Type, soglia 1 | #11353 `Type <- (Al<=0.9, ID<=9, Mg<=0.9) [RHS<=1]` | #11382 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11413 `Type <- (Al<=0.9, ID<=1, Na<=0.7) [RHS<=0]` | #11535, #11550, #11553, #11562, #11633 | a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #11467 `Type <- (ID<=3, Na<=0.1) [RHS<=0]` | #11416, #11426, #11434, #11441, #11450, #11527, #11554, #11569, #11576, #11635, #11641, #11643 | condizione ridondante × 12 |
| RHS=Type, soglia 0 | #11417 `Type <- (Al<=0.5, ID<=5, Na<=0.1) [RHS<=0]` | #11555, #11636, #11642, #11644 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #11420 `Type <- (Al<=0.2, ID<=8, Mg<=0.2, Na<=0.3, Si<=0.1) [RHS<=0]` | #11500 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=Type, soglia 0 | #11427 `Type <- (Ca<=1, ID<=6, Mg<=0, Na<=0.4) [RHS<=0]` | #11421, #11423, #11435, #11451, #11473, #11474, #11522, #11532, #11546, #11548, #11602, #11603, #11604 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=Type, soglia 0 | #11631 `Type <- (Al<=0.3, ID<=5, Na<=0.3, Si<=0.2) [RHS<=0]` | #11422 | condizione ridondante × 1 |
| RHS=Type, soglia 0 | #11429 `Type <- (Ca<=1, ID<=4, Mg<=0.3, Na<=0.2) [RHS<=0]` | #11437, #11454, #11525, #11528 | a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=Type, soglia 0 | #11447 `Type <- (ID<=4, K<=0, Mg<=0.2, Na<=0.9) [RHS<=0]` | #11448, #11449, #11477, #11478, #11480, #11482, #11490, #11499, #11508, #11509, #11542, #11543, #11545, #11559, #11574, #11575, #11577, #11597, #11600, #11601, #11621, #11622, #11623 | a parità di distanza, si tiene la prima nell'ordine del file × 12; condizione ridondante × 11 |
| RHS=Type, soglia 0 | #11567 `Type <- (Ca<=1, ID<=1, K<=0.4) [RHS<=0]` | #11507, #11607, #11617 | condizione ridondante × 3 |
| RHS=Type, soglia 0 | #11524 `Type <- (Al<=0.3, ID<=5, Mg<=0.3, Na<=0.2) [RHS<=0]` | #11521, #11526 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=Ba, soglia RHS=3) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 10001 | `Ba <- (Al<=0.9) [RHS<=3]` | 613 |
| 10009 | `Ba <- (Type<=9) [RHS<=3]` | 828 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 72.83%; il minimo è 72.83%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 11648 a 9680 regole riduce il termine quadratico di circa **1.4 volte** ((11648/9680)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 8932 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/glass/glass_22_1/soglia_9/rfd_potate_glass_22_1_soglia_9.csv`
