# Benchmark RENUVER — restaurant_52_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 906 | -356 (28.2%) |
| Precision | 0.7857 | 0.7857 | +0.0000 |
| Recall | 0.2115 | 0.2115 | +0.0000 |
| F1-Score | 0.3333 | 0.3333 | +0.0000 |
| Tempo (s) | 298.74 | 248.37 | -16.9% |
| Speedup | — | +16.9% | — |
| Pruning Ratio | — | 28.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 14 | 14 |
| Celle corrette | 11 | 11 |

## Lettura del risultato

A soglia 12 il pruning elimina 356 regole su 1262 (28.2%). La Precision passa da 0.7857 a 0.7857, la Recall da 0.2115 a 0.2115, l'F1 da 0.3333 a 0.3333. Il tempo passa da 298.74 s a 248.37 s (Speedup +16.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
