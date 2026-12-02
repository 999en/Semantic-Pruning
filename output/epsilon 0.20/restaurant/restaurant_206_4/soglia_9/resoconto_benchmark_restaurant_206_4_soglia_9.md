# Benchmark RENUVER — restaurant_206_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 226 | -219 (49.2%) |
| Precision | 0.8571 | 0.8571 | +0.0000 |
| Recall | 0.1748 | 0.1748 | +0.0000 |
| F1-Score | 0.2903 | 0.2903 | +0.0000 |
| Tempo (s) | 123.26 | 43.46 | -64.7% |
| Speedup | — | +64.7% | — |
| Pruning Ratio | — | 49.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 42 | 42 |
| Celle corrette | 36 | 36 |

## Lettura del risultato

A soglia 9 il pruning elimina 219 regole su 445 (49.2%). La Precision passa da 0.8571 a 0.8571, la Recall da 0.1748 a 0.1748, l'F1 da 0.2903 a 0.2903. Il tempo passa da 123.26 s a 43.46 s (Speedup +64.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
