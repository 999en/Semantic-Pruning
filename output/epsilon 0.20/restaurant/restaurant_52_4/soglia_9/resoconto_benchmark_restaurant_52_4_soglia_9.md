# Benchmark RENUVER — restaurant_52_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 225 | -220 (49.4%) |
| Precision | 0.8000 | 0.8000 | +0.0000 |
| Recall | 0.1538 | 0.1538 | +0.0000 |
| F1-Score | 0.2581 | 0.2581 | +0.0000 |
| Tempo (s) | 81.99 | 53.34 | -34.9% |
| Speedup | — | +34.9% | — |
| Pruning Ratio | — | 49.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 10 | 10 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 9 il pruning elimina 220 regole su 445 (49.4%). La Precision passa da 0.8000 a 0.8000, la Recall da 0.1538 a 0.1538, l'F1 da 0.2581 a 0.2581. Il tempo passa da 81.99 s a 53.34 s (Speedup +34.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
