# Benchmark RENUVER — restaurant_206_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 60 | -64 (51.6%) |
| Precision | 0.7000 | 0.7000 | +0.0000 |
| Recall | 0.1019 | 0.1019 | +0.0000 |
| F1-Score | 0.1780 | 0.1780 | +0.0000 |
| Tempo (s) | 60.79 | 13.55 | -77.7% |
| Speedup | — | +77.7% | — |
| Pruning Ratio | — | 51.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 30 | 30 |
| Celle corrette | 21 | 21 |

## Lettura del risultato

A soglia 6 il pruning elimina 64 regole su 124 (51.6%). La Precision passa da 0.7000 a 0.7000, la Recall da 0.1019 a 0.1019, l'F1 da 0.1780 a 0.1780. Il tempo passa da 60.79 s a 13.55 s (Speedup +77.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
