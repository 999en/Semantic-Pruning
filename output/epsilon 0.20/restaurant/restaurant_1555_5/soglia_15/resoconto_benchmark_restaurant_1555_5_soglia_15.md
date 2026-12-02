# Benchmark RENUVER — restaurant_1555_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1401 | -560 (28.6%) |
| Precision | 0.5072 | 0.5000 | -0.0072 |
| Recall | 0.1576 | 0.1543 | -0.0032 |
| F1-Score | 0.2404 | 0.2359 | -0.0046 |
| Tempo (s) | 2177.52 | 1537.55 | -29.4% |
| Speedup | — | +29.4% | — |
| Pruning Ratio | — | 28.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 483 | 480 |
| Celle corrette | 245 | 240 |

## Lettura del risultato

A soglia 15 il pruning elimina 560 regole su 1961 (28.6%). La Precision passa da 0.5072 a 0.5000, la Recall da 0.1576 a 0.1543, l'F1 da 0.2404 a 0.2359. Il tempo passa da 2177.52 s a 1537.55 s (Speedup +29.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
