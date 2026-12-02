# Benchmark RENUVER — restaurant_206_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 838 | -424 (33.6%) |
| Precision | 0.7119 | 0.6949 | -0.0169 |
| Recall | 0.2039 | 0.1990 | -0.0049 |
| F1-Score | 0.3170 | 0.3094 | -0.0075 |
| Tempo (s) | 628.70 | 422.37 | -32.8% |
| Speedup | — | +32.8% | — |
| Pruning Ratio | — | 33.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 59 | 59 |
| Celle corrette | 42 | 41 |

## Lettura del risultato

A soglia 12 il pruning elimina 424 regole su 1262 (33.6%). La Precision passa da 0.7119 a 0.6949, la Recall da 0.2039 a 0.1990, l'F1 da 0.3170 a 0.3094. Il tempo passa da 628.70 s a 422.37 s (Speedup +32.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
