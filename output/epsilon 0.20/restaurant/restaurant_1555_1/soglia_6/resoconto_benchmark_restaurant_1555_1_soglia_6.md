# Benchmark RENUVER — restaurant_1555_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 71 | -53 (42.7%) |
| Precision | 0.6863 | 0.6800 | -0.0063 |
| Recall | 0.0450 | 0.0437 | -0.0013 |
| F1-Score | 0.0845 | 0.0822 | -0.0023 |
| Tempo (s) | 40.50 | 13.54 | -66.6% |
| Speedup | — | +66.6% | — |
| Pruning Ratio | — | 42.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 102 | 100 |
| Celle corrette | 70 | 68 |

## Lettura del risultato

A soglia 6 il pruning elimina 53 regole su 124 (42.7%). La Precision passa da 0.6863 a 0.6800, la Recall da 0.0450 a 0.0437, l'F1 da 0.0845 a 0.0822. Il tempo passa da 40.50 s a 13.54 s (Speedup +66.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
