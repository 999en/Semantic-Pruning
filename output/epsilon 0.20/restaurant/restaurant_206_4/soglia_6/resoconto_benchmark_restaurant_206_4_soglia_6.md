# Benchmark RENUVER — restaurant_206_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 68 | -56 (45.2%) |
| Precision | 0.8000 | 0.8000 | +0.0000 |
| Recall | 0.1359 | 0.1359 | +0.0000 |
| F1-Score | 0.2324 | 0.2324 | +0.0000 |
| Tempo (s) | 54.75 | 25.22 | -53.9% |
| Speedup | — | +53.9% | — |
| Pruning Ratio | — | 45.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 35 | 35 |
| Celle corrette | 28 | 28 |

## Lettura del risultato

A soglia 6 il pruning elimina 56 regole su 124 (45.2%). La Precision passa da 0.8000 a 0.8000, la Recall da 0.1359 a 0.1359, l'F1 da 0.2324 a 0.2324. Il tempo passa da 54.75 s a 25.22 s (Speedup +53.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
