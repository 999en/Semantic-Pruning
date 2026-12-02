# Benchmark RENUVER — restaurant_259_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 236 | -209 (47.0%) |
| Precision | 0.7500 | 0.7500 | +0.0000 |
| Recall | 0.1737 | 0.1737 | +0.0000 |
| F1-Score | 0.2821 | 0.2821 | +0.0000 |
| Tempo (s) | 141.91 | 50.98 | -64.1% |
| Speedup | — | +64.1% | — |
| Pruning Ratio | — | 47.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 60 | 60 |
| Celle corrette | 45 | 45 |

## Lettura del risultato

A soglia 9 il pruning elimina 209 regole su 445 (47.0%). La Precision passa da 0.7500 a 0.7500, la Recall da 0.1737 a 0.1737, l'F1 da 0.2821 a 0.2821. Il tempo passa da 141.91 s a 50.98 s (Speedup +64.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
