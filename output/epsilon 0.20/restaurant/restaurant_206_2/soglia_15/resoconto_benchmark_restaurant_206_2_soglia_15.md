# Benchmark RENUVER — restaurant_206_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1320 | -641 (32.7%) |
| Precision | 0.3415 | 0.3537 | +0.0122 |
| Recall | 0.1359 | 0.1408 | +0.0049 |
| F1-Score | 0.1944 | 0.2014 | +0.0069 |
| Tempo (s) | 1069.20 | 694.10 | -35.1% |
| Speedup | — | +35.1% | — |
| Pruning Ratio | — | 32.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 82 | 82 |
| Celle corrette | 28 | 29 |

## Lettura del risultato

A soglia 15 il pruning elimina 641 regole su 1961 (32.7%). La Precision passa da 0.3415 a 0.3537, la Recall da 0.1359 a 0.1408, l'F1 da 0.1944 a 0.2014. Il tempo passa da 1069.20 s a 694.10 s (Speedup +35.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
