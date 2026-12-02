# Benchmark RENUVER — restaurant_1037_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 292 | -153 (34.4%) |
| Precision | 0.7519 | 0.7500 | -0.0019 |
| Recall | 0.0935 | 0.0926 | -0.0010 |
| F1-Score | 0.1664 | 0.1648 | -0.0016 |
| Tempo (s) | 133.59 | 66.66 | -50.1% |
| Speedup | — | +50.1% | — |
| Pruning Ratio | — | 34.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 129 | 128 |
| Celle corrette | 97 | 96 |

## Lettura del risultato

A soglia 9 il pruning elimina 153 regole su 445 (34.4%). La Precision passa da 0.7519 a 0.7500, la Recall da 0.0935 a 0.0926, l'F1 da 0.1664 a 0.1648. Il tempo passa da 133.59 s a 66.66 s (Speedup +50.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
