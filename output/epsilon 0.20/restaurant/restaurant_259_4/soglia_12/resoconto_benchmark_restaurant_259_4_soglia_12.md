# Benchmark RENUVER — restaurant_259_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 811 | -451 (35.7%) |
| Precision | 0.6824 | 0.6824 | +0.0000 |
| Recall | 0.2239 | 0.2239 | +0.0000 |
| F1-Score | 0.3372 | 0.3372 | +0.0000 |
| Tempo (s) | 658.73 | 436.35 | -33.8% |
| Speedup | — | +33.8% | — |
| Pruning Ratio | — | 35.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 85 | 85 |
| Celle corrette | 58 | 58 |

## Lettura del risultato

A soglia 12 il pruning elimina 451 regole su 1262 (35.7%). La Precision passa da 0.6824 a 0.6824, la Recall da 0.2239 a 0.2239, l'F1 da 0.3372 a 0.3372. Il tempo passa da 658.73 s a 436.35 s (Speedup +33.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
