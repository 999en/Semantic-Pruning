# Benchmark RENUVER — restaurant_1037_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 829 | -433 (34.3%) |
| Precision | 0.6473 | 0.6136 | -0.0337 |
| Recall | 0.1823 | 0.1745 | -0.0077 |
| F1-Score | 0.2844 | 0.2718 | -0.0127 |
| Tempo (s) | 1247.59 | 838.82 | -32.8% |
| Speedup | — | +32.8% | — |
| Pruning Ratio | — | 34.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 292 | 295 |
| Celle corrette | 189 | 181 |

## Lettura del risultato

A soglia 12 il pruning elimina 433 regole su 1262 (34.3%). La Precision passa da 0.6473 a 0.6136, la Recall da 0.1823 a 0.1745, l'F1 da 0.2844 a 0.2718. Il tempo passa da 1247.59 s a 838.82 s (Speedup +32.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
