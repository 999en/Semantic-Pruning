# Benchmark RENUVER — restaurant_2074_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1342 | -619 (31.6%) |
| Precision | 0.2594 | 0.2645 | +0.0051 |
| Recall | 0.1427 | 0.1451 | +0.0024 |
| F1-Score | 0.1841 | 0.1874 | +0.0033 |
| Tempo (s) | 4771.12 | 3568.09 | -25.2% |
| Speedup | — | +25.2% | — |
| Pruning Ratio | — | 31.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 1141 | 1138 |
| Celle corrette | 296 | 301 |

## Lettura del risultato

A soglia 15 il pruning elimina 619 regole su 1961 (31.6%). La Precision passa da 0.2594 a 0.2645, la Recall da 0.1427 a 0.1451, l'F1 da 0.1841 a 0.1874. Il tempo passa da 4771.12 s a 3568.09 s (Speedup +25.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
