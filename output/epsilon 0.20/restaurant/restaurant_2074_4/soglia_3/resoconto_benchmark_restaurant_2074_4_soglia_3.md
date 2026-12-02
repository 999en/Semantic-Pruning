# Benchmark RENUVER — restaurant_2074_4, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_4.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_4_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 23 | -2 (8.0%) |
| Precision | 0.5385 | 0.1429 | -0.3956 |
| Recall | 0.0135 | 0.0019 | -0.0116 |
| F1-Score | 0.0263 | 0.0038 | -0.0225 |
| Tempo (s) | 7.90 | 6.23 | -21.1% |
| Speedup | — | +21.1% | — |
| Pruning Ratio | — | 8.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 52 | 28 |
| Celle corrette | 28 | 4 |

## Lettura del risultato

A soglia 3 il pruning elimina 2 regole su 25 (8.0%). La Precision passa da 0.5385 a 0.1429, la Recall da 0.0135 a 0.0019, l'F1 da 0.0263 a 0.0038. Il tempo passa da 7.90 s a 6.23 s (Speedup +21.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
