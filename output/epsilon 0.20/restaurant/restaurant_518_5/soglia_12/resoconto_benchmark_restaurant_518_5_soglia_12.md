# Benchmark RENUVER — restaurant_518_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 860 | -402 (31.9%) |
| Precision | 0.7246 | 0.7007 | -0.0239 |
| Recall | 0.1931 | 0.1853 | -0.0077 |
| F1-Score | 0.3049 | 0.2931 | -0.0117 |
| Tempo (s) | 939.66 | 708.84 | -24.6% |
| Speedup | — | +24.6% | — |
| Pruning Ratio | — | 31.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 138 | 137 |
| Celle corrette | 100 | 96 |

## Lettura del risultato

A soglia 12 il pruning elimina 402 regole su 1262 (31.9%). La Precision passa da 0.7246 a 0.7007, la Recall da 0.1931 a 0.1853, l'F1 da 0.3049 a 0.2931. Il tempo passa da 939.66 s a 708.84 s (Speedup +24.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
