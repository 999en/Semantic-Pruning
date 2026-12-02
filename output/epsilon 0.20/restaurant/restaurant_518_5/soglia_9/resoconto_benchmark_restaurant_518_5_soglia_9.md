# Benchmark RENUVER — restaurant_518_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 290 | -155 (34.8%) |
| Precision | 0.7901 | 0.7901 | +0.0000 |
| Recall | 0.1236 | 0.1236 | +0.0000 |
| F1-Score | 0.2137 | 0.2137 | +0.0000 |
| Tempo (s) | 123.79 | 68.61 | -44.6% |
| Speedup | — | +44.6% | — |
| Pruning Ratio | — | 34.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 81 | 81 |
| Celle corrette | 64 | 64 |

## Lettura del risultato

A soglia 9 il pruning elimina 155 regole su 445 (34.8%). La Precision passa da 0.7901 a 0.7901, la Recall da 0.1236 a 0.1236, l'F1 da 0.2137 a 0.2137. Il tempo passa da 123.79 s a 68.61 s (Speedup +44.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
