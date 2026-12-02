# Benchmark RENUVER — restaurant_52_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 84 | -40 (32.3%) |
| Precision | 0.5714 | 0.5714 | +0.0000 |
| Recall | 0.0769 | 0.0769 | +0.0000 |
| F1-Score | 0.1356 | 0.1356 | +0.0000 |
| Tempo (s) | 44.39 | 33.73 | -24.0% |
| Speedup | — | +24.0% | — |
| Pruning Ratio | — | 32.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 7 | 7 |
| Celle corrette | 4 | 4 |

## Lettura del risultato

A soglia 6 il pruning elimina 40 regole su 124 (32.3%). La Precision passa da 0.5714 a 0.5714, la Recall da 0.0769 a 0.0769, l'F1 da 0.1356 a 0.1356. Il tempo passa da 44.39 s a 33.73 s (Speedup +24.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
