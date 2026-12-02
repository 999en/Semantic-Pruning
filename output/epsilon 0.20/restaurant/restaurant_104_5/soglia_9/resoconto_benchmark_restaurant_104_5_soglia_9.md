# Benchmark RENUVER — restaurant_104_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 248 | -197 (44.3%) |
| Precision | 0.9375 | 0.9375 | +0.0000 |
| Recall | 0.1442 | 0.1442 | +0.0000 |
| F1-Score | 0.2500 | 0.2500 | +0.0000 |
| Tempo (s) | 88.09 | 25.89 | -70.6% |
| Speedup | — | +70.6% | — |
| Pruning Ratio | — | 44.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 16 | 16 |
| Celle corrette | 15 | 15 |

## Lettura del risultato

A soglia 9 il pruning elimina 197 regole su 445 (44.3%). La Precision passa da 0.9375 a 0.9375, la Recall da 0.1442 a 0.1442, l'F1 da 0.2500 a 0.2500. Il tempo passa da 88.09 s a 25.89 s (Speedup +70.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
