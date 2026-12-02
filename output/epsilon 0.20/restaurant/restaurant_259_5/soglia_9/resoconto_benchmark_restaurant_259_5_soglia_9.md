# Benchmark RENUVER — restaurant_259_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 295 | -150 (33.7%) |
| Precision | 0.8545 | 0.8491 | -0.0055 |
| Recall | 0.1815 | 0.1737 | -0.0077 |
| F1-Score | 0.2994 | 0.2885 | -0.0109 |
| Tempo (s) | 129.93 | 65.87 | -49.3% |
| Speedup | — | +49.3% | — |
| Pruning Ratio | — | 33.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 55 | 53 |
| Celle corrette | 47 | 45 |

## Lettura del risultato

A soglia 9 il pruning elimina 150 regole su 445 (33.7%). La Precision passa da 0.8545 a 0.8491, la Recall da 0.1815 a 0.1737, l'F1 da 0.2994 a 0.2885. Il tempo passa da 129.93 s a 65.87 s (Speedup +49.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
