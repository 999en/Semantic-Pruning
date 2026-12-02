# Benchmark RENUVER — restaurant_259_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 63 | -61 (49.2%) |
| Precision | 0.7609 | 0.7609 | +0.0000 |
| Recall | 0.1351 | 0.1351 | +0.0000 |
| F1-Score | 0.2295 | 0.2295 | +0.0000 |
| Tempo (s) | 57.48 | 19.15 | -66.7% |
| Speedup | — | +66.7% | — |
| Pruning Ratio | — | 49.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 46 | 46 |
| Celle corrette | 35 | 35 |

## Lettura del risultato

A soglia 6 il pruning elimina 61 regole su 124 (49.2%). La Precision passa da 0.7609 a 0.7609, la Recall da 0.1351 a 0.1351, l'F1 da 0.2295 a 0.2295. Il tempo passa da 57.48 s a 19.15 s (Speedup +66.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
