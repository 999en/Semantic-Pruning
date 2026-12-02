# Benchmark RENUVER — restaurant_206_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 764 | -498 (39.5%) |
| Precision | 0.7727 | 0.7424 | -0.0303 |
| Recall | 0.2476 | 0.2379 | -0.0097 |
| F1-Score | 0.3750 | 0.3603 | -0.0147 |
| Tempo (s) | 556.24 | 331.72 | -40.4% |
| Speedup | — | +40.4% | — |
| Pruning Ratio | — | 39.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 66 | 66 |
| Celle corrette | 51 | 49 |

## Lettura del risultato

A soglia 12 il pruning elimina 498 regole su 1262 (39.5%). La Precision passa da 0.7727 a 0.7424, la Recall da 0.2476 a 0.2379, l'F1 da 0.3750 a 0.3603. Il tempo passa da 556.24 s a 331.72 s (Speedup +40.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
