# Benchmark RENUVER — restaurant_1037_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1326 | -635 (32.4%) |
| Precision | 0.4971 | 0.4886 | -0.0086 |
| Recall | 0.1668 | 0.1649 | -0.0019 |
| F1-Score | 0.2498 | 0.2466 | -0.0032 |
| Tempo (s) | 2138.29 | 1503.22 | -29.7% |
| Speedup | — | +29.7% | — |
| Pruning Ratio | — | 32.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 348 | 350 |
| Celle corrette | 173 | 171 |

## Lettura del risultato

A soglia 15 il pruning elimina 635 regole su 1961 (32.4%). La Precision passa da 0.4971 a 0.4886, la Recall da 0.1668 a 0.1649, l'F1 da 0.2498 a 0.2466. Il tempo passa da 2138.29 s a 1503.22 s (Speedup +29.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
