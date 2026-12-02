# Benchmark RENUVER — restaurant_52_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 278 | -167 (37.5%) |
| Precision | 0.9091 | 0.9091 | +0.0000 |
| Recall | 0.1923 | 0.1923 | +0.0000 |
| F1-Score | 0.3175 | 0.3175 | +0.0000 |
| Tempo (s) | 82.86 | 54.16 | -34.6% |
| Speedup | — | +34.6% | — |
| Pruning Ratio | — | 37.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 11 | 11 |
| Celle corrette | 10 | 10 |

## Lettura del risultato

A soglia 9 il pruning elimina 167 regole su 445 (37.5%). La Precision passa da 0.9091 a 0.9091, la Recall da 0.1923 a 0.1923, l'F1 da 0.3175 a 0.3175. Il tempo passa da 82.86 s a 54.16 s (Speedup +34.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
