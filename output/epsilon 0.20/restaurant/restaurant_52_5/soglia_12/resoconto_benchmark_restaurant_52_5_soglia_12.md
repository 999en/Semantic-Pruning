# Benchmark RENUVER — restaurant_52_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 835 | -427 (33.8%) |
| Precision | 0.8571 | 0.8571 | +0.0000 |
| Recall | 0.2308 | 0.2308 | +0.0000 |
| F1-Score | 0.3636 | 0.3636 | +0.0000 |
| Tempo (s) | 298.44 | 162.48 | -45.6% |
| Speedup | — | +45.6% | — |
| Pruning Ratio | — | 33.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 14 | 14 |
| Celle corrette | 12 | 12 |

## Lettura del risultato

A soglia 12 il pruning elimina 427 regole su 1262 (33.8%). La Precision passa da 0.8571 a 0.8571, la Recall da 0.2308 a 0.2308, l'F1 da 0.3636 a 0.3636. Il tempo passa da 298.44 s a 162.48 s (Speedup +45.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
