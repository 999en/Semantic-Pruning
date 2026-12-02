# Benchmark RENUVER — restaurant_2074_2, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_2.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_2_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 376 | -69 (15.5%) |
| Precision | 0.5978 | 0.5934 | -0.0044 |
| Recall | 0.0265 | 0.0260 | -0.0005 |
| F1-Score | 0.0508 | 0.0499 | -0.0009 |
| Tempo (s) | 88.85 | 74.15 | -16.5% |
| Speedup | — | +16.5% | — |
| Pruning Ratio | — | 15.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 92 | 91 |
| Celle corrette | 55 | 54 |

## Lettura del risultato

A soglia 9 il pruning elimina 69 regole su 445 (15.5%). La Precision passa da 0.5978 a 0.5934, la Recall da 0.0265 a 0.0260, l'F1 da 0.0508 a 0.0499. Il tempo passa da 88.85 s a 74.15 s (Speedup +16.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
