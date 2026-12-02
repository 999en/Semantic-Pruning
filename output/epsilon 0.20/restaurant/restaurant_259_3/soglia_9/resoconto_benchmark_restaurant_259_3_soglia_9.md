# Benchmark RENUVER — restaurant_259_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 273 | -172 (38.7%) |
| Precision | 0.8919 | 0.8919 | +0.0000 |
| Recall | 0.1274 | 0.1274 | +0.0000 |
| F1-Score | 0.2230 | 0.2230 | +0.0000 |
| Tempo (s) | 93.39 | 36.80 | -60.6% |
| Speedup | — | +60.6% | — |
| Pruning Ratio | — | 38.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 37 | 37 |
| Celle corrette | 33 | 33 |

## Lettura del risultato

A soglia 9 il pruning elimina 172 regole su 445 (38.7%). La Precision passa da 0.8919 a 0.8919, la Recall da 0.1274 a 0.1274, l'F1 da 0.2230 a 0.2230. Il tempo passa da 93.39 s a 36.80 s (Speedup +60.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
