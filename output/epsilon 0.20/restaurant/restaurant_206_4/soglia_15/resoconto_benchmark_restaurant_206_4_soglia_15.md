# Benchmark RENUVER — restaurant_206_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1166 | -795 (40.5%) |
| Precision | 0.4138 | 0.4045 | -0.0093 |
| Recall | 0.1748 | 0.1748 | +0.0000 |
| F1-Score | 0.2457 | 0.2441 | -0.0017 |
| Tempo (s) | 1052.17 | 582.70 | -44.6% |
| Speedup | — | +44.6% | — |
| Pruning Ratio | — | 40.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 87 | 89 |
| Celle corrette | 36 | 36 |

## Lettura del risultato

A soglia 15 il pruning elimina 795 regole su 1961 (40.5%). La Precision passa da 0.4138 a 0.4045, la Recall da 0.1748 a 0.1748, l'F1 da 0.2457 a 0.2441. Il tempo passa da 1052.17 s a 582.70 s (Speedup +44.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
