# Benchmark RENUVER — restaurant_155_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 77 | -47 (37.9%) |
| Precision | 0.7143 | 0.6842 | -0.0301 |
| Recall | 0.0968 | 0.0839 | -0.0129 |
| F1-Score | 0.1705 | 0.1494 | -0.0210 |
| Tempo (s) | 43.37 | 17.02 | -60.8% |
| Speedup | — | +60.8% | — |
| Pruning Ratio | — | 37.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 21 | 19 |
| Celle corrette | 15 | 13 |

## Lettura del risultato

A soglia 6 il pruning elimina 47 regole su 124 (37.9%). La Precision passa da 0.7143 a 0.6842, la Recall da 0.0968 a 0.0839, l'F1 da 0.1705 a 0.1494. Il tempo passa da 43.37 s a 17.02 s (Speedup +60.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
