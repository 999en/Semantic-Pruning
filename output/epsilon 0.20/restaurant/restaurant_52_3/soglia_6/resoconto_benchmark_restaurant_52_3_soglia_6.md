# Benchmark RENUVER — restaurant_52_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 103 | -21 (16.9%) |
| Precision | 0.7500 | 0.7500 | +0.0000 |
| Recall | 0.1154 | 0.1154 | +0.0000 |
| F1-Score | 0.2000 | 0.2000 | +0.0000 |
| Tempo (s) | 45.29 | 37.02 | -18.3% |
| Speedup | — | +18.3% | — |
| Pruning Ratio | — | 16.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 8 | 8 |
| Celle corrette | 6 | 6 |

## Lettura del risultato

A soglia 6 il pruning elimina 21 regole su 124 (16.9%). La Precision passa da 0.7500 a 0.7500, la Recall da 0.1154 a 0.1154, l'F1 da 0.2000 a 0.2000. Il tempo passa da 45.29 s a 37.02 s (Speedup +18.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
