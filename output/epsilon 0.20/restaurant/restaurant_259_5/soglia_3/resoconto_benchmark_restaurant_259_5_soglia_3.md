# Benchmark RENUVER — restaurant_259_5, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_5.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_5_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 22 | -3 (12.0%) |
| Precision | 0.7333 | 0.7333 | +0.0000 |
| Recall | 0.0425 | 0.0425 | +0.0000 |
| F1-Score | 0.0803 | 0.0803 | +0.0000 |
| Tempo (s) | 10.94 | 9.82 | -10.3% |
| Speedup | — | +10.3% | — |
| Pruning Ratio | — | 12.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 15 | 15 |
| Celle corrette | 11 | 11 |

## Lettura del risultato

A soglia 3 il pruning elimina 3 regole su 25 (12.0%). La Precision passa da 0.7333 a 0.7333, la Recall da 0.0425 a 0.0425, l'F1 da 0.0803 a 0.0803. Il tempo passa da 10.94 s a 9.82 s (Speedup +10.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
