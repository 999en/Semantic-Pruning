# Benchmark RENUVER — restaurant_259_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1252 | -709 (36.2%) |
| Precision | 0.3333 | 0.3091 | -0.0242 |
| Recall | 0.1390 | 0.1313 | -0.0077 |
| F1-Score | 0.1962 | 0.1843 | -0.0119 |
| Tempo (s) | 1338.22 | 793.39 | -40.7% |
| Speedup | — | +40.7% | — |
| Pruning Ratio | — | 36.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 108 | 110 |
| Celle corrette | 36 | 34 |

## Lettura del risultato

A soglia 15 il pruning elimina 709 regole su 1961 (36.2%). La Precision passa da 0.3333 a 0.3091, la Recall da 0.1390 a 0.1313, l'F1 da 0.1962 a 0.1843. Il tempo passa da 1338.22 s a 793.39 s (Speedup +40.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
