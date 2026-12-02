# Benchmark RENUVER — restaurant_259_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1225 | -736 (37.5%) |
| Precision | 0.3100 | 0.2871 | -0.0229 |
| Recall | 0.1197 | 0.1120 | -0.0077 |
| F1-Score | 0.1727 | 0.1611 | -0.0116 |
| Tempo (s) | 1241.00 | 647.56 | -47.8% |
| Speedup | — | +47.8% | — |
| Pruning Ratio | — | 37.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 100 | 101 |
| Celle corrette | 31 | 29 |

## Lettura del risultato

A soglia 15 il pruning elimina 736 regole su 1961 (37.5%). La Precision passa da 0.3100 a 0.2871, la Recall da 0.1197 a 0.1120, l'F1 da 0.1727 a 0.1611. Il tempo passa da 1241.00 s a 647.56 s (Speedup +47.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
