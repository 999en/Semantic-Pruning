# Benchmark RENUVER — restaurant_259_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 919 | -343 (27.2%) |
| Precision | 0.7857 | 0.7805 | -0.0052 |
| Recall | 0.2548 | 0.2471 | -0.0077 |
| F1-Score | 0.3848 | 0.3754 | -0.0095 |
| Tempo (s) | 676.90 | 495.30 | -26.8% |
| Speedup | — | +26.8% | — |
| Pruning Ratio | — | 27.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 84 | 82 |
| Celle corrette | 66 | 64 |

## Lettura del risultato

A soglia 12 il pruning elimina 343 regole su 1262 (27.2%). La Precision passa da 0.7857 a 0.7805, la Recall da 0.2548 a 0.2471, l'F1 da 0.3848 a 0.3754. Il tempo passa da 676.90 s a 495.30 s (Speedup +26.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
