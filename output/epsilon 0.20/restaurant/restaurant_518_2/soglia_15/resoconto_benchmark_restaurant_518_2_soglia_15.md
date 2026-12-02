# Benchmark RENUVER — restaurant_518_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1400 | -561 (28.6%) |
| Precision | 0.4088 | 0.4011 | -0.0078 |
| Recall | 0.1429 | 0.1448 | +0.0019 |
| F1-Score | 0.2117 | 0.2128 | +0.0010 |
| Tempo (s) | 2059.25 | 1572.62 | -23.6% |
| Speedup | — | +23.6% | — |
| Pruning Ratio | — | 28.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 181 | 187 |
| Celle corrette | 74 | 75 |

## Lettura del risultato

A soglia 15 il pruning elimina 561 regole su 1961 (28.6%). La Precision passa da 0.4088 a 0.4011, la Recall da 0.1429 a 0.1448, l'F1 da 0.2117 a 0.2128. Il tempo passa da 2059.25 s a 1572.62 s (Speedup +23.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
