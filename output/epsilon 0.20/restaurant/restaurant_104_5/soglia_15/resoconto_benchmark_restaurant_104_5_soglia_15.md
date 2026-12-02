# Benchmark RENUVER — restaurant_104_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1147 | -814 (41.5%) |
| Precision | 0.5135 | 0.4722 | -0.0413 |
| Recall | 0.1827 | 0.1635 | -0.0192 |
| F1-Score | 0.2695 | 0.2429 | -0.0266 |
| Tempo (s) | 634.61 | 335.34 | -47.2% |
| Speedup | — | +47.2% | — |
| Pruning Ratio | — | 41.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 37 | 36 |
| Celle corrette | 19 | 17 |

## Lettura del risultato

A soglia 15 il pruning elimina 814 regole su 1961 (41.5%). La Precision passa da 0.5135 a 0.4722, la Recall da 0.1827 a 0.1635, l'F1 da 0.2695 a 0.2429. Il tempo passa da 634.61 s a 335.34 s (Speedup +47.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
