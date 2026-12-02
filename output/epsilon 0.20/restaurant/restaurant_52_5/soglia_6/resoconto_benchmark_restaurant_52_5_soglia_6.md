# Benchmark RENUVER — restaurant_52_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 98 | -26 (21.0%) |
| Precision | 0.8889 | 0.8889 | +0.0000 |
| Recall | 0.1538 | 0.1538 | +0.0000 |
| F1-Score | 0.2623 | 0.2623 | +0.0000 |
| Tempo (s) | 44.06 | 9.94 | -77.4% |
| Speedup | — | +77.4% | — |
| Pruning Ratio | — | 21.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 9 | 9 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 6 il pruning elimina 26 regole su 124 (21.0%). La Precision passa da 0.8889 a 0.8889, la Recall da 0.1538 a 0.1538, l'F1 da 0.2623 a 0.2623. Il tempo passa da 44.06 s a 9.94 s (Speedup +77.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
