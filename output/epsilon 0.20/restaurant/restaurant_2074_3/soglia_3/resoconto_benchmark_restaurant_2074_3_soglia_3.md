# Benchmark RENUVER — restaurant_2074_3, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_3.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_3_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 23 | -2 (8.0%) |
| Precision | 0.6136 | 0.6136 | +0.0000 |
| Recall | 0.0130 | 0.0130 | +0.0000 |
| F1-Score | 0.0255 | 0.0255 | +0.0000 |
| Tempo (s) | 9.53 | 8.77 | -7.9% |
| Speedup | — | +7.9% | — |
| Pruning Ratio | — | 8.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 44 | 44 |
| Celle corrette | 27 | 27 |

## Lettura del risultato

A soglia 3 il pruning elimina 2 regole su 25 (8.0%). La Precision passa da 0.6136 a 0.6136, la Recall da 0.0130 a 0.0130, l'F1 da 0.0255 a 0.0255. Il tempo passa da 9.53 s a 8.77 s (Speedup +7.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
