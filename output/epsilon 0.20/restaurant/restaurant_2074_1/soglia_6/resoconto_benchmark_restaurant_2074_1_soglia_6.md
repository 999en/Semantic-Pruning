# Benchmark RENUVER — restaurant_2074_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 88 | -36 (29.0%) |
| Precision | 0.5976 | 0.5976 | +0.0000 |
| Recall | 0.0236 | 0.0236 | +0.0000 |
| F1-Score | 0.0455 | 0.0455 | +0.0000 |
| Tempo (s) | 32.43 | 13.20 | -59.3% |
| Speedup | — | +59.3% | — |
| Pruning Ratio | — | 29.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 82 | 82 |
| Celle corrette | 49 | 49 |

## Lettura del risultato

A soglia 6 il pruning elimina 36 regole su 124 (29.0%). La Precision passa da 0.5976 a 0.5976, la Recall da 0.0236 a 0.0236, l'F1 da 0.0455 a 0.0455. Il tempo passa da 32.43 s a 13.20 s (Speedup +59.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
