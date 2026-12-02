# Potatura semantica delle RFD — bridges_28_5, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_28_5.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 13075 |
| RFD rimosse | 1636 |
| Riduzione | 11.1% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 13075 |
| Cluster con più di una RFD | 236 |
| Cluster da una sola RFD | 12839 |
| RFD con donor set vuoto (non fuse) | 12699 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.27x |

## Lettura del risultato

La riduzione è 11.1% (1636 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 236 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=PURPOSE, soglia RHS=7. Cluster di 2 regole; rappresentante scelta: #4998 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=7]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4963 | `PURPOSE <- (CLEAR-G<=12, ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=7]` | 5 | 20 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 4998 | `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=7]` | 4 | 22 | 0.0000 | 0.0000 | **rappresentante** |

La regola #4963 ha 5 attributi LHS contro 4 di #4998, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=PURPOSE, soglia RHS=8. Cluster di 8 regole; rappresentante scelta: #4843 `PURPOSE <- (SPAN<=12) [RHS<=8]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 4838 | `PURPOSE <- (RIVER<=12) [RHS<=8]` | 1 | 351 | 1.0887 | 0.1488 | sbilanciata (somma distanze 1.0887 contro 0.1488) |
| 4843 | `PURPOSE <- (SPAN<=12) [RHS<=8]` | 1 | 336 | 0.1488 | 0.0000 | **rappresentante** |
| 4845 | `PURPOSE <- (CLEAR-G<=12) [RHS<=8]` | 1 | 388 | 0.1598 | 0.0000 | sbilanciata (somma distanze 0.1598 contro 0.1488) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #4843 ha la somma di distanze minima (0.1488). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #4838 (1.0887). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LOCATION, soglia 12 | #2508 `LOCATION <- (LANES<=1.2, LENGTH<=80, RIVER<=1, T-OR-D<=12) [RHS<=12]` | #2516, #2572, #2577, #2612, #2720, #2761 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 12 | #2509 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=12]` | #2682, #2776, #2781 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 12 | #2515 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=12]` | #2565, #2610, #2624 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 12 | #2534 `LOCATION <- (LENGTH<=70, PURPOSE<=6, REL-L<=12, SPAN<=5, T-OR-D<=12, TYPE<=3) [RHS<=12]` | #2654, #2689, #2691, #2751, #2756 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2566 `LOCATION <- (LENGTH<=10, RIVER<=1, SPAN<=5) [RHS<=12]` | #2567, #2591, #2601, #2650, #2688, #2702, #2757 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 12 | #2696 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=7) [RHS<=12]` | #2607, #2658 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 12 | #2608 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=12]` | #2717, #2718, #2768, #2774 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2883 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, REL-L<=0, TYPE<=6) [RHS<=11]` | #2801, #2901 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 11 | #2849 `LOCATION <- (ERECTED<=5, LANES<=1.2, REL-L<=1, RIVER<=1, SPAN<=5) [RHS<=11]` | #2912 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 11 | #2908 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=11]` | #2856, #2873, #2902 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 11 | #2862 `LOCATION <- (ID<=1, LENGTH<=40, RIVER<=11, TYPE<=6) [RHS<=11]` | #2863, #2864 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 11 | #2907 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=11]` | #2870, #2874, #2914, #2915 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 10 | #2924 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, MATERIAL<=4, REL-L<=1, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=10]` | #2932, #2939, #2942, #2970 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #2925 `LOCATION <- (CLEAR-G<=12, ERECTED<=4, MATERIAL<=4, REL-L<=1, RIVER<=1, SPAN<=5, TYPE<=6) [RHS<=10]` | #2938, #2963, #2968 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 10 | #2961 `LOCATION <- (ERECTED<=5, LENGTH<=110, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=10]` | #2930, #2934 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 10 | #2972 `LOCATION <- (ID<=2, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1) [RHS<=10]` | #2977 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 9 | #2986 `LOCATION <- (LANES<=1.2, LENGTH<=20, RIVER<=11) [RHS<=9]` | #2981, #2984, #2987 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 8 | #3042 `LOCATION <- (ID<=1, LENGTH<=10, RIVER<=11) [RHS<=8]` | #2999, #3023, #3070 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #3040 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=50, PURPOSE<=6, TYPE<=4) [RHS<=8]` | #3006, #3031, #3082 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 8 | #3012 `LOCATION <- (LENGTH<=50, PURPOSE<=6, REL-L<=12, SPAN<=5, T-OR-D<=12, TYPE<=3) [RHS<=8]` | #3046, #3057, #3058, #3069, #3079 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LOCATION, soglia 8 | #3025 `LOCATION <- (CLEAR-G<=12, ERECTED<=3, ID<=1, MATERIAL<=4, RIVER<=1, SPAN<=5, TYPE<=5) [RHS<=8]` | #3026, #3068 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3099 `LOCATION <- (LANES<=1.2, LENGTH<=40, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3100, #3111, #3151, #3152, #3165, #3184, #3192, #3200, #3226, #3228, #3262 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 5 |
| RHS=LOCATION, soglia 7 | #3106 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=110, REL-L<=0, RIVER<=1, T-OR-D<=12) [RHS<=7]` | #3160 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3396 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, REL-L<=0, TYPE<=5) [RHS<=7]` | #3112, #3114, #3125, #3140, #3245, #3246, #3250, #3322, #3405, #3408, #3419 | condizione ridondante × 11 |
| RHS=LOCATION, soglia 7 | #3268 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, TYPE<=4) [RHS<=7]` | #3126, #3216, #3406 | condizione ridondante × 3 |
| RHS=LOCATION, soglia 7 | #3150 `LOCATION <- (LENGTH<=50, PURPOSE<=6, REL-L<=1, SPAN<=5, T-OR-D<=12, TYPE<=3) [RHS<=7]` | #3357, #3371, #3430 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 7 | #3185 `LOCATION <- (ID<=1, LENGTH<=70, PURPOSE<=6, T-OR-D<=12, TYPE<=3) [RHS<=7]` | #3229 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3195 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=40, PURPOSE<=6, REL-L<=1, RIVER<=12, TYPE<=6) [RHS<=7]` | #3247, #3321, #3418 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=LOCATION, soglia 7 | #3329 `LOCATION <- (CLEAR-G<=12, LENGTH<=10, REL-L<=0, TYPE<=6) [RHS<=7]` | #3214, #3282 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 7 | #3269 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, PURPOSE<=6, TYPE<=7) [RHS<=7]` | #3215, #3231, #3272, #3352 | condizione ridondante × 4 |
| RHS=LOCATION, soglia 6 | #3541 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, ID<=1, MATERIAL<=4, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=4) [RHS<=6]` | #3542, #3799 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LOCATION, soglia 6 | #3562 `LOCATION <- (CLEAR-G<=12, LENGTH<=50, PURPOSE<=6, REL-L<=1, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=6]` | #3589, #3757 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #3906 `LOCATION <- (LANES<=1.2, LENGTH<=10, RIVER<=11) [RHS<=5]` | #3942, #3957, #3990, #4004, #4051 | condizione ridondante × 5 |
| RHS=LOCATION, soglia 5 | #4036 `LOCATION <- (CLEAR-G<=12, ERECTED<=2, ID<=1, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=4) [RHS<=5]` | #3984, #4037 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 5 | #4072 `LOCATION <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=10, PURPOSE<=6, TYPE<=5) [RHS<=5]` | #4024, #4073 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 4 | #4081 `LOCATION <- (ERECTED<=5, ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=5) [RHS<=4]` | #4082, #4083, #4092, #4105, #4184, #4195, #4207, #4250, #4262 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LOCATION, soglia 4 | #4087 `LOCATION <- (ERECTED<=12, LENGTH<=20, RIVER<=11) [RHS<=4]` | #4183, #4230 | condizione ridondante × 2 |
| RHS=LOCATION, soglia 3 | #4365 `LOCATION <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=0, RIVER<=11) [RHS<=3]` | #4424 | condizione ridondante × 1 |
| RHS=LOCATION, soglia 3 | #4466 `LOCATION <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=3]` | #4405, #4519, #4530 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4599 `LOCATION <- (CLEAR-G<=12, ID<=1, LENGTH<=0, RIVER<=11, TYPE<=5) [RHS<=2]` | #4636, #4647, #4674 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LOCATION, soglia 2 | #4642 `LOCATION <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #4632, #4643, #4673 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 8 | #4843 `PURPOSE <- (SPAN<=12) [RHS<=8]` | #4838, #4839, #4840, #4844, #4845, #4847, #4848 | sbilanciata × 7 |
| RHS=PURPOSE, soglia 7 | #4851 `PURPOSE <- (ERECTED<=3, REL-L<=0, RIVER<=11, SPAN<=12) [RHS<=7]` | #4988 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4853 `PURPOSE <- (LENGTH<=40, SPAN<=3, TYPE<=5) [RHS<=7]` | #4854, #4855, #4888, #4892, #4923 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 7 | #4887 `PURPOSE <- (ERECTED<=12, LENGTH<=120, TYPE<=3) [RHS<=7]` | #4856, #4912 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4857 `PURPOSE <- (ERECTED<=0, ID<=1) [RHS<=7]` | #4941, #4970, #4971, #5000 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 7 | #4858 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4895, #4911, #4922, #4962, #4999 | sbilanciata × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5014 `PURPOSE <- (ERECTED<=6, LOCATION<=12, SPAN<=3) [RHS<=7]` | #4859, #4945, #4964, #5012, #5013 | condizione ridondante × 3; sbilanciata × 2 |
| RHS=PURPOSE, soglia 7 | #4861 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=12, SPAN<=12) [RHS<=7]` | #4903, #4967, #4985 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #5032 `PURPOSE <- (ERECTED<=6, LENGTH<=0) [RHS<=7]` | #4864 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4865 `PURPOSE <- (ERECTED<=6, LENGTH<=120, SPAN<=3) [RHS<=7]` | #4891, #4986 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4871 `PURPOSE <- (LENGTH<=90, LOCATION<=0, REL-L<=0) [RHS<=7]` | #4883, #4896, #4899, #4904, #4949, #5016 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=PURPOSE, soglia 7 | #4872 `PURPOSE <- (ERECTED<=2, LOCATION<=9, MATERIAL<=4) [RHS<=7]` | #4875, #4878 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4873 `PURPOSE <- (ERECTED<=3, LOCATION<=7, MATERIAL<=4) [RHS<=7]` | #4960, #4978, #5006 | sbilanciata × 2; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4874 `PURPOSE <- (ERECTED<=4, LOCATION<=9, MATERIAL<=2) [RHS<=7]` | #4924, #4931 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4877 `PURPOSE <- (ERECTED<=3, ID<=1, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4936 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4880 `PURPOSE <- (ERECTED<=3, ID<=1, LOCATION<=12, REL-L<=0, SPAN<=12) [RHS<=7]` | #5027 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4881 `PURPOSE <- (ERECTED<=3, LOCATION<=8, REL-L<=0) [RHS<=7]` | #4918 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4885 `PURPOSE <- (ERECTED<=3, LENGTH<=120, TYPE<=7) [RHS<=7]` | #4989 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4889 `PURPOSE <- (ERECTED<=3, ID<=1, LENGTH<=120) [RHS<=7]` | #4943, #4981, #5022 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #5024 `PURPOSE <- (ERECTED<=6, RIVER<=11, SPAN<=3) [RHS<=7]` | #4893, #4961, #5010, #5023 | condizione ridondante × 3; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4976 `PURPOSE <- (ERECTED<=4, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4902 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4906 `PURPOSE <- (ERECTED<=1, ID<=1, REL-L<=0) [RHS<=7]` | #4940, #5001 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 7 | #4907 `PURPOSE <- (ERECTED<=6, LENGTH<=120, REL-L<=0, SPAN<=5) [RHS<=7]` | #4980 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4914 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, LOCATION<=9, RIVER<=11) [RHS<=7]` | #4953 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4915 `PURPOSE <- (ERECTED<=2, RIVER<=11, TYPE<=7) [RHS<=7]` | #4925, #4957 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4920 `PURPOSE <- (ERECTED<=1, TYPE<=7) [RHS<=7]` | #4942, #5020 | a parità di distanza, si tiene la prima nell'ordine del file × 1; sbilanciata × 1 |
| RHS=PURPOSE, soglia 7 | #4921 `PURPOSE <- (ERECTED<=4, RIVER<=11, T-OR-D<=12, TYPE<=5) [RHS<=7]` | #5003 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4926 `PURPOSE <- (CLEAR-G<=12, ERECTED<=3, ID<=1, LOCATION<=9) [RHS<=7]` | #4968 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4938 `PURPOSE <- (ERECTED<=12, ID<=1, LENGTH<=120, TYPE<=3) [RHS<=7]` | #4930 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4932 `PURPOSE <- (ERECTED<=12, LOCATION<=12, MATERIAL<=2, SPAN<=12) [RHS<=7]` | #4965 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4935 `PURPOSE <- (ERECTED<=4, ID<=1, RIVER<=11, SPAN<=5) [RHS<=7]` | #4937 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4939 `PURPOSE <- (ERECTED<=4, ID<=1, LOCATION<=9, TYPE<=5) [RHS<=7]` | #4969 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4958 `PURPOSE <- (CLEAR-G<=12, ERECTED<=2, LOCATION<=12) [RHS<=7]` | #4975 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 7 | #4998 `PURPOSE <- (ERECTED<=4, MATERIAL<=2, RIVER<=11, T-OR-D<=12) [RHS<=7]` | #4963 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #5008 `PURPOSE <- (LENGTH<=40, REL-L<=1, TYPE<=4) [RHS<=7]` | #4972 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 7 | #4979 `PURPOSE <- (LENGTH<=20, TYPE<=4) [RHS<=7]` | #4973 | condizione ridondante × 1 |
| RHS=PURPOSE, soglia 6 | #5051 `PURPOSE <- (ERECTED<=2, LOCATION<=2, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #5034, #5036, #5037, #5044, #5050, #5066, #5067, #5071, #5072 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 6 | #5052 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, T-OR-D<=12, TYPE<=6) [RHS<=6]` | #5035, #5039, #5045, #5046, #5047, #5063 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 6 | #5040 `PURPOSE <- (ERECTED<=3, LANES<=0.9, LOCATION<=4, MATERIAL<=4, REL-L<=0, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #5070 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 4 | #5073 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5075, #5077, #5079, #5081, #5082, #5085, #5086, #5088, #5089, #5095, #5098, #5099, #5103 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 4 | #5074 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=4]` | #5091, #5093, #5100 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #5145 `PURPOSE <- (ERECTED<=0, LOCATION<=12, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #5104, #5161, #5191, #5239, #5298, #5460, #5467, #5506, #5528, #5547, #5605, #5616, #5640, #5667, #5702, #5795, #5818, #5819 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5119 `PURPOSE <- (ERECTED<=2, LANES<=1.2, LOCATION<=2, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #5105, #5106, #5107, #5108, #5180, #5181, #5182, #5183, #5209, #5213, #5214, #5222, #5293, #5340, #5411, #5446, #5461, #5462, #5502, #5503, #5504, #5505, #5544, #5565, #5585, #5586, #5587, #5588, #5607, #5608, #5610, #5612, #5614, #5615, #5722 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 8 |
| RHS=PURPOSE, soglia 0 | #5153 `PURPOSE <- (ERECTED<=0, MATERIAL<=4, RIVER<=12, TYPE<=4) [RHS<=0]` | #5110, #5164 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5146 `PURPOSE <- (ERECTED<=2, LOCATION<=3, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #5111, #5149, #5172, #5186, #5201, #5224, #5225, #5226, #5227, #5282, #5290, #5412, #5415, #5416, #5443, #5444, #5445, #5449, #5450, #5464, #5465, #5476, #5482, #5483, #5507, #5514, #5529, #5535, #5536, #5619, #5641, #5700, #5760, #5763, #5798, #5817, #5841, #5842 | condizione ridondante × 36; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=PURPOSE, soglia 0 | #5281 `PURPOSE <- (ERECTED<=5, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=5, TYPE<=5) [RHS<=0]` | #5112, #5374, #5406, #5408, #5413, #5414, #5442, #5448, #5788 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #5345 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, T-OR-D<=12) [RHS<=0]` | #5118, #5122, #5295, #5600, #5734 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #5346 `PURPOSE <- (ERECTED<=2, LOCATION<=3, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #5120, #5123, #5163, #5192, #5200, #5210, #5223, #5242, #5268, #5296, #5512, #5513, #5566, #5584, #5601, #5604, #5735 | condizione ridondante × 17 |
| RHS=PURPOSE, soglia 0 | #5347 `PURPOSE <- (ERECTED<=1, LOCATION<=5, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #5121, #5736, #5796 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5131 `PURPOSE <- (ERECTED<=0, REL-L<=0, RIVER<=12, TYPE<=5) [RHS<=0]` | #5387, #5689 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=PURPOSE, soglia 0 | #5133 `PURPOSE <- (ERECTED<=0, LANES<=1.2, REL-L<=0, T-OR-D<=12) [RHS<=0]` | #5136, #5139, #5140, #5154, #5160, #5162, #5166, #5208, #5233, #5240, #5250, #5252, #5254, #5257, #5258, #5284, #5294, #5299, #5301, #5307, #5308, #5343, #5375, #5385, #5402, #5409, #5453, #5454, #5463, #5468, #5472, #5494, #5495, #5497, #5524, #5534, #5546, #5583, #5606, #5666, #5683, #5738, #5739, #5770, #5774, #5784, #5820, #5822, #5843 | condizione ridondante × 42; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=PURPOSE, soglia 0 | #5557 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=0, RIVER<=11) [RHS<=0]` | #5142, #5207, #5297, #5315, #5680, #5723, #5785, #5803 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #5143 `PURPOSE <- (ERECTED<=0, LOCATION<=4, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #5152, #5645, #5691, #5693, #5694, #5697, #5761, #5811 | condizione ridondante × 8 |
| RHS=PURPOSE, soglia 0 | #5144 `PURPOSE <- (ERECTED<=1, LOCATION<=4, MATERIAL<=4, TYPE<=4) [RHS<=0]` | #5147, #5170, #5319, #5475, #5621, #5654, #5701, #5762, #5816 | condizione ridondante × 9 |
| RHS=PURPOSE, soglia 0 | #5404 `PURPOSE <- (ERECTED<=3, LOCATION<=5, MATERIAL<=4, REL-L<=0, SPAN<=5, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #5165, #5371, #5441, #5447 | condizione ridondante × 4 |
| RHS=PURPOSE, soglia 0 | #5611 `PURPOSE <- (ERECTED<=2, LOCATION<=5, MATERIAL<=2, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #5211, #5212, #5613 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5256 `PURPOSE <- (CLEAR-G<=12, LANES<=0.9, LOCATION<=0, REL-L<=12) [RHS<=0]` | #5562 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=PURPOSE, soglia 0 | #5821 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, REL-L<=1, SPAN<=12, T-OR-D<=12) [RHS<=0]` | #5267, #5306 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5797 `PURPOSE <- (ERECTED<=2, LOCATION<=5, REL-L<=0, SPAN<=3, TYPE<=5) [RHS<=0]` | #5370, #5581 | condizione ridondante × 2 |
| RHS=PURPOSE, soglia 0 | #5622 `PURPOSE <- (ERECTED<=1, LOCATION<=5, MATERIAL<=4, SPAN<=12, TYPE<=4) [RHS<=0]` | #5410, #5500, #5656 | condizione ridondante × 3 |
| RHS=PURPOSE, soglia 0 | #5550 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=3, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #5469, #5509, #5510, #5708, #5765 | condizione ridondante × 5 |
| RHS=PURPOSE, soglia 0 | #5551 `PURPOSE <- (ID<=1, LANES<=0.9, LOCATION<=1, MATERIAL<=4, SPAN<=5) [RHS<=0]` | #5511 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 100 | #5846 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=12, TYPE<=4) [RHS<=100]` | #5844 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 50 | #5903 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, TYPE<=5) [RHS<=50]` | #5897, #5899, #5900, #5901, #5902, #5904, #5905, #5906, #5907, #5908, #5909, #5910, #5911, #5912, #5913 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LENGTH, soglia 0 | #6150 `LENGTH <- (ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=0, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #6016, #6068, #6085, #6093 | condizione ridondante × 4 |
| RHS=LENGTH, soglia 0 | #6132 `LENGTH <- (ID<=1, LOCATION<=0, REL-L<=0, SPAN<=5, T-OR-D<=12, TYPE<=4) [RHS<=0]` | #6073, #6092, #6169 | condizione ridondante × 3 |
| RHS=LANES, soglia 1 | #6194 `LANES <- (CLEAR-G<=12, ID<=1, LOCATION<=0, REL-L<=12, T-OR-D<=12) [RHS<=1]` | #6442 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6221, #6298 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #7317 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #6535, #6582, #6613, #6614, #6639, #6640, #6835, #6903, #7114, #7232, #7262, #7408, #7418, #7462, #7577 | condizione ridondante × 15 |
| RHS=LANES, soglia 0 | #6597 `LANES <- (CLEAR-G<=12, ERECTED<=7, LENGTH<=70, PURPOSE<=6, REL-L<=1, TYPE<=5) [RHS<=0]` | #6598, #6975, #7064, #7299, #7314, #7315 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #6635 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #6724, #6963, #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #7327 `LANES <- (CLEAR-G<=12, ID<=1, LOCATION<=0, PURPOSE<=7, REL-L<=12, T-OR-D<=12) [RHS<=0]` | #6637, #6638 | condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #6714 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, RIVER<=11, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #7161, #7162, #7246, #7443 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 2 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #6978, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8111 `CLEAR-G <- (LENGTH<=10, LOCATION<=7, MATERIAL<=2) [RHS<=0]` | #7732, #7738, #7777, #7796, #7831, #7848, #7890, #7904, #7938, #7971, #7973, #7996, #8008, #8071, #8145, #8148, #8187, #8207, #8208, #8211, #8212, #8250, #8265, #8296, #8303, #8310, #8328, #8329, #8334, #8348, #8383 | condizione ridondante × 30; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7733 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, SPAN<=5) [RHS<=0]` | #7768, #7824, #7880, #7924, #7955, #8075, #8167, #8345 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7763 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #7734, #7743, #7756, #7764, #7765, #7769, #7779, #7784, #7785, #7788, #7798, #7807, #7826, #7842, #7844, #7846, #7858, #7859, #7860, #7870, #7871, #7873, #7882, #7909, #7929, #7931, #7945, #7948, #7949, #7950, #7951, #7957, #7970, #7975, #7984, #7985, #7986, #7987, #7997, #7999, #8001, #8005, #8015, #8018, #8019, #8028, #8037, #8038, #8048, #8049, #8051, #8052, #8080, #8084, #8109, #8120, #8123, #8131, #8138, #8159, #8161, #8182, #8192, #8194, #8196, #8197, #8198, #8213, #8214, #8215, #8222, #8229, #8238, #8263, #8277, #8279, #8284, #8286, #8287, #8295, #8304, #8305, #8308, #8309, #8315, #8336, #8347, #8362, #8391, #8410, #8411, #8414 | condizione ridondante × 86; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #8035 `CLEAR-G <- (LOCATION<=0, MATERIAL<=4, TYPE<=5) [RHS<=0]` | #7736, #7851, #8086, #8092 | condizione ridondante × 4 |
| RHS=CLEAR-G, soglia 0 | #7819 `CLEAR-G <- (LENGTH<=0, MATERIAL<=2, SPAN<=5) [RHS<=0]` | #7742, #7762, #7789, #7794, #7800, #7816, #7857, #7917, #7918, #7919, #7920, #7921, #7954, #8093, #8096, #8098, #8136, #8206, #8278, #8280, #8281, #8344, #8353, #8372, #8402, #8422 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7760 `CLEAR-G <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #7754, #7827, #7861, #8108 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7878 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7759, #7792, #7805, #7902, #7908, #7912, #7937, #7964, #7981, #8003, #8059, #8162, #8166, #8174, #8175, #8227, #8233, #8285, #8288, #8291, #8356, #8398 | condizione ridondante × 22 |
| RHS=CLEAR-G, soglia 0 | #7761 `CLEAR-G <- (ERECTED<=12, LENGTH<=40, MATERIAL<=2, REL-L<=1) [RHS<=0]` | #7781, #7790, #7795, #7829, #7907, #7910, #7927, #7928, #8128, #8146, #8168, #8169, #8170, #8171, #8186, #8203, #8307 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=CLEAR-G, soglia 0 | #7906 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, REL-L<=1, RIVER<=1) [RHS<=0]` | #7770, #7786, #7830, #7886, #7974, #8033, #8046, #8078, #8087, #8129, #8221, #8271, #8387 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7905 `CLEAR-G <- (LENGTH<=70, MATERIAL<=2, REL-L<=0, RIVER<=1) [RHS<=0]` | #7771, #7772, #7791, #7793, #7808, #7809, #7823, #7864, #7876, #7932, #7977, #8045, #8076, #8088, #8220, #8262, #8273, #8274, #8349, #8350 | condizione ridondante × 17; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #7780 `CLEAR-G <- (LENGTH<=70, LOCATION<=12, MATERIAL<=2, REL-L<=1, RIVER<=12, T-OR-D<=12) [RHS<=0]` | #7801 | condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #7806 `CLEAR-G <- (LANES<=1.2, LENGTH<=0, MATERIAL<=4) [RHS<=0]` | #7815, #7834, #7856, #7944, #8095, #8110, #8205, #8298, #8337, #8412, #8413 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7934 `CLEAR-G <- (LANES<=0.9, LENGTH<=70, LOCATION<=4, REL-L<=1, TYPE<=7) [RHS<=0]` | #7863, #7901, #7979, #8058, #8081, #8232, #8248, #8299, #8351 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8089 `CLEAR-G <- (LENGTH<=50, LOCATION<=12, REL-L<=0, TYPE<=5) [RHS<=0]` | #7865, #7922, #7936, #7978, #8047, #8223, #8264, #8311, #8388, #8399 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8371 `CLEAR-G <- (ERECTED<=12, LENGTH<=70, SPAN<=3, TYPE<=5) [RHS<=0]` | #7877, #8204, #8268, #8297, #8346, #8401 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7896 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, REL-L<=1, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #8041, #8216, #8256, #8380 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7958 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #7899, #7956, #7976, #7983, #8134, #8149, #8150, #8183, #8184, #8228, #8358, #8374 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #8431 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #7952, #7972, #8094, #8097, #8099, #8153, #8245, #8338, #8370, #8373, #8382 | condizione ridondante × 11 |
| RHS=CLEAR-G, soglia 0 | #8006 `CLEAR-G <- (ERECTED<=7, LENGTH<=70, RIVER<=1, T-OR-D<=12) [RHS<=0]` | #8042, #8067, #8163, #8165, #8210 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #8224 `CLEAR-G <- (ERECTED<=12, LANES<=0.9, LOCATION<=1, T-OR-D<=12) [RHS<=0]` | #8064, #8068, #8240, #8276, #8408 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #8283 `CLEAR-G <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #8357 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8455 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=9, PURPOSE<=6, REL-L<=1, TYPE<=4) [RHS<=0]` | #8436, #8437, #8438, #8442, #8456, #8477, #8478, #8479, #8497, #8539, #8586, #8596, #8683, #8791, #8824, #8994, #9040 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8444 `T-OR-D <- (LENGTH<=0, SPAN<=5) [RHS<=0]` | #8447, #8450, #8460, #8461, #8468, #8485, #8487, #8488, #8492, #8493, #8496, #8505, #8522, #8523, #8524, #8565, #8566, #8567, #8568, #8569, #8570, #8592, #8610, #8630, #8631, #8635, #8636, #8642, #8643, #8653, #8654, #8657, #8662, #8672, #8673, #8675, #8698, #8700, #8702, #8719, #8733, #8735, #8739, #8747, #8769, #8771, #8781, #8782, #8783, #8784, #8807, #8808, #8809, #8816, #8827, #8840, #8841, #8844, #8856, #8857, #8858, #8877, #8906, #8908, #8914, #8920, #8921, #8938, #8966, #8968, #8991, #9006, #9007, #9008, #9010, #9021, #9028, #9034, #9035, #9049, #9051, #9053, #9062, #9063, #9080, #9091 | condizione ridondante × 82; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=T-OR-D, soglia 0 | #8469 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=3, REL-L<=1, SPAN<=5) [RHS<=0]` | #8454, #8470, #8564, #8595, #8616, #8620, #8688, #8776, #8891, #8993, #9032 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8542 `T-OR-D <- (ERECTED<=3, LOCATION<=2, PURPOSE<=6, SPAN<=12) [RHS<=0]` | #8472, #8498, #8500, #8589, #8618, #8621, #8665, #8691, #8693, #8712, #8714, #8812, #8983 | condizione ridondante × 13 |
| RHS=T-OR-D, soglia 0 | #8649 `T-OR-D <- (ERECTED<=2, ID<=1, LOCATION<=1) [RHS<=0]` | #8499, #8619, #8729, #8786, #8787, #8788, #8811, #8818, #8836, #8901, #8977, #8997, #9018, #9046, #9047, #9048 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8545 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=4, SPAN<=5, TYPE<=5) [RHS<=0]` | #8563, #8623, #8686 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8546 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=12, SPAN<=3, TYPE<=4) [RHS<=0]` | #8547, #8684, #8799, #8831, #8846, #8868, #9013 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8588 `T-OR-D <- (ERECTED<=12, ID<=1, LOCATION<=7, PURPOSE<=6, REL-L<=12, TYPE<=4) [RHS<=0]` | #8659, #8687, #8814, #8973, #9004 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8593 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=12) [RHS<=0]` | #8723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8777 `T-OR-D <- (ID<=1, LANES<=1.2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #8964 | condizione ridondante × 1 |
| RHS=T-OR-D, soglia 0 | #8930 `T-OR-D <- (ID<=1, LANES<=1.2, LOCATION<=12, MATERIAL<=4, SPAN<=5, TYPE<=4) [RHS<=0]` | #8894, #9033 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9297 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=7, REL-L<=0) [RHS<=3]` | #9125, #9148, #9165, #9173, #9197, #9229, #9320, #9322, #9356, #9357, #9393, #9395, #9413, #9478, #9484, #9504 | condizione ridondante × 15; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9311 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=3]` | #9129, #9167, #9168, #9169, #9196, #9206, #9207, #9276, #9289, #9307, #9316, #9351, #9367, #9368, #9369, #9370, #9394, #9443, #9444, #9448, #9463, #9474, #9500, #9530 | condizione ridondante × 23; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9516 `MATERIAL <- (LENGTH<=120, LOCATION<=1, REL-L<=0, SPAN<=5) [RHS<=3]` | #9132, #9139, #9140, #9150, #9155, #9164, #9208, #9219, #9222, #9224, #9226, #9237, #9242, #9253, #9268, #9273, #9290, #9292, #9306, #9346, #9364, #9371, #9373, #9375, #9383, #9390, #9398, #9407, #9425, #9437, #9439, #9445, #9447, #9495, #9507 | condizione ridondante × 35 |
| RHS=MATERIAL, soglia 3 | #9133 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #9134, #9256, #9522 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9259 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #9146, #9154, #9159, #9198, #9210, #9220, #9225, #9231, #9241, #9245, #9269, #9275, #9291, #9293, #9302, #9325, #9327, #9337, #9355, #9365, #9372, #9374, #9376, #9384, #9406, #9424, #9432, #9446, #9471, #9490, #9508, #9509, #9518, #9519 | condizione ridondante × 34 |
| RHS=MATERIAL, soglia 3 | #9151 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, TYPE<=6) [RHS<=3]` | #9299, #9321, #9409 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 3 | #9201 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #9176, #9221, #9240, #9305, #9414, #9415, #9418, #9464, #9526, #9531 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9177, #9282, #9411, #9412, #9416 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9540 `MATERIAL <- (ERECTED<=5, LENGTH<=30) [RHS<=3]` | #9187, #9277 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9189 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, REL-L<=0) [RHS<=3]` | #9332 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9239 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=11, REL-L<=0, TYPE<=7) [RHS<=3]` | #9421 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9258 `MATERIAL <- (CLEAR-G<=12, ERECTED<=12, LOCATION<=0, REL-L<=12) [RHS<=3]` | #9262 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9263 `MATERIAL <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=110, LOCATION<=6) [RHS<=3]` | #9405 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9429 `MATERIAL <- (CLEAR-G<=12, ERECTED<=11, LOCATION<=0) [RHS<=3]` | #9264, #9267, #9457, #9470 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 3 | #9265 `MATERIAL <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=110, LOCATION<=8) [RHS<=3]` | #9266 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9272 `MATERIAL <- (ID<=1, LOCATION<=0, REL-L<=0) [RHS<=3]` | #9544 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9323 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=1) [RHS<=3]` | #9505 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9331 `MATERIAL <- (CLEAR-G<=12, LOCATION<=0, REL-L<=0, SPAN<=5, TYPE<=7) [RHS<=3]` | #9534 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10139 `MATERIAL <- (CLEAR-G<=12, ERECTED<=6, LOCATION<=0) [RHS<=0]` | #9549, #9840, #9841, #9901 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9558 `MATERIAL <- (LENGTH<=120, LOCATION<=0, TYPE<=3) [RHS<=0]` | #9616, #9617, #9818, #9948, #9951, #9953, #10028, #10120, #10306 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 0 | #9563 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #9564, #9938, #9939, #10270 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10125 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=5, TYPE<=5) [RHS<=0]` | #9575, #9576, #9836, #9838, #10192, #10193, #10194, #10200, #10210, #10211 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #10237 `MATERIAL <- (ID<=1, LENGTH<=110, REL-L<=0, TYPE<=3) [RHS<=0]` | #9609, #9697, #9931 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9628 `MATERIAL <- (ID<=1, LANES<=1.2, LENGTH<=120, SPAN<=5, TYPE<=3) [RHS<=0]` | #9768, #9801, #9831, #9858, #9860, #9862, #9863, #9895, #9911, #10047, #10048, #10191, #10196, #10212, #10275 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=MATERIAL, soglia 0 | #10037 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=4, TYPE<=5) [RHS<=0]` | #9683, #9716, #9717, #9731, #9732, #10089, #10096, #10097, #10110, #10124 | condizione ridondante × 10 |
| RHS=MATERIAL, soglia 0 | #9789 `MATERIAL <- (LANES<=1.2, LENGTH<=120, LOCATION<=4, REL-L<=12, TYPE<=4) [RHS<=0]` | #9713, #9790, #10130, #10138 | sbilanciata × 2; condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10290 `MATERIAL <- (LENGTH<=70, REL-L<=0, SPAN<=5, TYPE<=3) [RHS<=0]` | #9741, #9788, #9837, #10197, #10215 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 0 | #9839 `MATERIAL <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #10128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10292 `MATERIAL <- (ID<=1, LENGTH<=120, LOCATION<=0) [RHS<=0]` | #9983, #9987, #10118 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10368 `SPAN <- (ERECTED<=3, LOCATION<=7, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10314, #10350, #10400, #10407, #10408, #10417, #10454, #10506 | condizione ridondante × 8 |
| RHS=SPAN, soglia 6 | #10338 `SPAN <- (LENGTH<=120, LOCATION<=2, REL-L<=1) [RHS<=6]` | #10315, #10318, #10339, #10374, #10411, #10481, #10512, #10518 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=SPAN, soglia 6 | #10451 `SPAN <- (LANES<=0.9, LOCATION<=0, MATERIAL<=2, T-OR-D<=12) [RHS<=6]` | #10316, #10329, #10366, #10386, #10487, #10489, #10505 | condizione ridondante × 7 |
| RHS=SPAN, soglia 6 | #10458 `SPAN <- (ERECTED<=0, LOCATION<=4) [RHS<=6]` | #10317, #10320, #10321, #10322, #10323, #10328, #10331, #10341, #10342, #10343, #10345, #10346, #10347, #10351, #10352, #10360, #10361, #10363, #10367, #10369, #10370, #10371, #10372, #10376, #10377, #10378, #10384, #10393, #10394, #10397, #10399, #10401, #10406, #10413, #10414, #10415, #10416, #10418, #10419, #10421, #10423, #10433, #10435, #10438, #10439, #10440, #10446, #10447, #10449, #10452, #10461, #10462, #10463, #10465, #10466, #10471, #10473, #10474, #10475, #10476, #10477, #10479, #10480, #10490, #10491, #10492, #10493, #10494, #10495, #10501, #10511, #10513 | condizione ridondante × 72 |
| RHS=SPAN, soglia 6 | #10379 `SPAN <- (ID<=1, LENGTH<=40) [RHS<=6]` | #10319, #10340, #10497 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10327 `SPAN <- (ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #10467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10332, #10333, #10395, #10404, #10469, #10470, #10472, #10484, #10485, #10502, #10503, #10509 | condizione ridondante × 12 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10354 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=3, REL-L<=0, RIVER<=11) [RHS<=6]` | #10335, #10358, #10445, #10482, #10520 | condizione ridondante × 5 |
| RHS=SPAN, soglia 6 | #10522 `SPAN <- (ERECTED<=1, LENGTH<=120) [RHS<=6]` | #10336, #10398 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10349 `SPAN <- (ERECTED<=9, LENGTH<=90, TYPE<=5) [RHS<=6]` | #10514 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10523 `SPAN <- (ERECTED<=3, LENGTH<=90) [RHS<=6]` | #10355, #10510 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10524 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #10356, #10455 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10359 `SPAN <- (ERECTED<=2, ID<=1, LANES<=1.2, PURPOSE<=6, REL-L<=12, RIVER<=11) [RHS<=6]` | #10457 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10515 `SPAN <- (ERECTED<=3, LENGTH<=120, PURPOSE<=6) [RHS<=6]` | #10364 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10380 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=7, T-OR-D<=12, TYPE<=4) [RHS<=6]` | #10426 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10427 `SPAN <- (LENGTH<=120, LOCATION<=1) [RHS<=6]` | #10381, #10425 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10448 `SPAN <- (ERECTED<=0, LOCATION<=12, T-OR-D<=12) [RHS<=6]` | #10382, #10383, #10389, #10392, #10396, #10403, #10409, #10420, #10422, #10432, #10434, #10436, #10450, #10460, #10483, #10526 | condizione ridondante × 16 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10391 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10444 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10412 `SPAN <- (LOCATION<=0, MATERIAL<=4, PURPOSE<=7, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10453 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10442 `SPAN <- (ERECTED<=3, ID<=1, PURPOSE<=6, REL-L<=0, RIVER<=11, TYPE<=4) [RHS<=6]` | #10424, #10486, #10521 | condizione ridondante × 3 |
| RHS=SPAN, soglia 4 | #10535 `SPAN <- (ERECTED<=0, LENGTH<=120) [RHS<=4]` | #10527 | condizione ridondante × 1 |
| RHS=SPAN, soglia 4 | #10528 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=120, TYPE<=6) [RHS<=4]` | #10533, #10534 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 4 | #10530 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #10529, #10531, #10532 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10561 `SPAN <- (ERECTED<=0, LENGTH<=120, RIVER<=11) [RHS<=0]` | #10539, #10540, #10541, #10543, #10544, #10545, #10546, #10547, #10550, #10552, #10555, #10560, #10565, #10568, #10570, #10571, #10572, #10577, #10578, #10581, #10588, #10589, #10590, #10594, #10595, #10597, #10602, #10603, #10611, #10618, #10631, #10633, #10640, #10641, #10642, #10646, #10655, #10656, #10657, #10663, #10666, #10672, #10673, #10680, #10690, #10694, #10701, #10702, #10704, #10705, #10717, #10719, #10726, #10730, #10736, #10744, #10756, #10757, #10758, #10761, #10769, #10770, #10771, #10772, #10781, #10789, #10796, #10798, #10799, #10800, #10801, #10802, #10803, #10804, #10806, #10807, #10829, #10830, #10831, #10833, #10834, #10838, #10839, #10840, #10841, #10845, #10847, #10855, #10867, #10878, #10879, #10880, #10896, #10904, #10905, #10911, #10912, #10917, #10924, #10926, #10936, #10937, #10939, #10944 | condizione ridondante × 94; a parità di distanza, si tiene la prima nell'ordine del file × 10 |
| RHS=SPAN, soglia 0 | #10679 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=120) [RHS<=0]` | #10556, #10557, #10582, #10583, #10596, #10622, #10624, #10625, #10626, #10632, #10637, #10654, #10667, #10687, #10734, #10750, #10815, #10825, #10826, #10851, #10873, #10876, #10877, #10901, #10916, #10929, #10930, #10931 | condizione ridondante × 27; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10715 `SPAN <- (ERECTED<=2, LENGTH<=70, LOCATION<=12) [RHS<=0]` | #10558, #10608, #10675, #10693, #10766, #10774, #10808, #10823, #10827, #10895 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10852 `SPAN <- (ERECTED<=2, LANES<=0.9, LENGTH<=100) [RHS<=0]` | #10579, #10592, #10606, #10643, #10659, #10660, #10669, #10685, #10713, #10735, #10739, #10816, #10907 | condizione ridondante × 13 |
| RHS=SPAN, soglia 0 | #10601 `SPAN <- (ID<=1, LOCATION<=0, PURPOSE<=7, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #10639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10676 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=12) [RHS<=0]` | #10697, #10703, #10729, #10731, #10749, #10783, #10805, #10836, #10842, #10846, #10857, #10871, #10882, #10903, #10938 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10714 `SPAN <- (CLEAR-G<=12, ERECTED<=2, ID<=1, LANES<=1.2, LOCATION<=12, MATERIAL<=4, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=0]` | #10824, #10885, #10940 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10773 `SPAN <- (ERECTED<=0, ID<=1, LANES<=1.2, RIVER<=11) [RHS<=0]` | #10819, #10872, #10902 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10946 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #11137, #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11113 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10966 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11077, #11103 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11129 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #10972, #10974, #10995, #10996, #11028, #11056, #11057, #11066, #11072, #11073, #11086, #11104, #11117, #11165 | condizione ridondante × 14 |
| RHS=REL-L, soglia 2 | #10982 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=2]` | #11128 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11031 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #10997 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11038 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11041 `REL-L <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065, #11202, #11230 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11067, #11131, #11172, #11236 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11216 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, TYPE<=5) [RHS<=2]` | #11085, #11159, #11197, #11235 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11093 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, RIVER<=11, SPAN<=5) [RHS<=2]` | #11150 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11143 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11226 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11512 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, SPAN<=5) [RHS<=1]` | #11247, #11405, #11608 | condizione ridondante × 3 |
| RHS=REL-L, soglia 1 | #11312 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11313, #11314, #11330, #11331, #11439, #11440, #11669 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11813 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11730, #11790, #11814, #11853, #11854, #11981, #11983, #11984, #12281, #12282, #12283, #12340, #12376, #12377, #12444, #12445, #12537 | condizione ridondante × 14; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #12138 `REL-L <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12426 | condizione ridondante × 1 |
| RHS=TYPE, soglia 8 | #12557 `TYPE <- (ERECTED<=6, LOCATION<=12) [RHS<=8]` | #12574 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 8 | #12559 `TYPE <- (T-OR-D<=12) [RHS<=8]` | #12562, #12575 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=TYPE, soglia 7 | #12602 `TYPE <- (ERECTED<=0, PURPOSE<=6, T-OR-D<=12) [RHS<=7]` | #12741 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=TYPE, soglia 7 | #12796 `TYPE <- (ERECTED<=1, LANES<=1.2, LOCATION<=1) [RHS<=7]` | #12687, #12772, #12912 | condizione ridondante × 3 |
| RHS=TYPE, soglia 7 | #12762 `TYPE <- (ERECTED<=6, LANES<=1.2, LOCATION<=1, MATERIAL<=2) [RHS<=7]` | #12914 | condizione ridondante × 1 |
| RHS=TYPE, soglia 6 | #13206 `TYPE <- (ERECTED<=0, LANES<=1.2, REL-L<=0) [RHS<=6]` | #13127, #13198, #13359 | condizione ridondante × 3 |
| RHS=TYPE, soglia 6 | #13442 `TYPE <- (ERECTED<=0, LANES<=1.2, PURPOSE<=6, T-OR-D<=12) [RHS<=6]` | #13413, #13508 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=PURPOSE, soglia RHS=8) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 4838 | `PURPOSE <- (RIVER<=12) [RHS<=8]` | 351 |
| 4849 | `PURPOSE <- (LANES<=1.2) [RHS<=8]` | 205 |

Copertura: Cov(A→B) = 56.85%, Cov(B→A) = 80.98%; il minimo è 56.85%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 13075 regole riduce il termine quadratico di circa **1.3 volte** ((14711/13075)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 12699 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_28_5/soglia_12/rfd_potate_bridges_28_5_soglia_12.csv`
