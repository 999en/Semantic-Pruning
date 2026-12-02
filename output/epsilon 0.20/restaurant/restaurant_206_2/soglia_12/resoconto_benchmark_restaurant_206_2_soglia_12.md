# Benchmark RENUVER — restaurant_206_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 862 | -400 (31.7%) |
| Precision | 0.7183 | 0.7042 | -0.0141 |
| Recall | 0.2476 | 0.2427 | -0.0049 |
| F1-Score | 0.3682 | 0.3610 | -0.0072 |
| Tempo (s) | 611.84 | 424.28 | -30.7% |
| Speedup | — | +30.7% | — |
| Pruning Ratio | — | 31.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 71 | 71 |
| Celle corrette | 51 | 50 |

## Lettura del risultato

A soglia 12 il pruning elimina 400 regole su 1262 (31.7%). La Precision passa da 0.7183 a 0.7042, la Recall da 0.2476 a 0.2427, l'F1 da 0.3682 a 0.3610. Il tempo passa da 611.84 s a 424.28 s (Speedup +30.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
