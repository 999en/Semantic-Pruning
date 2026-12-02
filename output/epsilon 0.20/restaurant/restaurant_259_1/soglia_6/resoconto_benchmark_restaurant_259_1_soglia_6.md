# Benchmark RENUVER — restaurant_259_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 70 | -54 (43.5%) |
| Precision | 0.7143 | 0.7143 | +0.0000 |
| Recall | 0.1158 | 0.1158 | +0.0000 |
| F1-Score | 0.1993 | 0.1993 | +0.0000 |
| Tempo (s) | 59.18 | 22.99 | -61.2% |
| Speedup | — | +61.2% | — |
| Pruning Ratio | — | 43.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 42 | 42 |
| Celle corrette | 30 | 30 |

## Lettura del risultato

A soglia 6 il pruning elimina 54 regole su 124 (43.5%). La Precision passa da 0.7143 a 0.7143, la Recall da 0.1158 a 0.1158, l'F1 da 0.1993 a 0.1993. Il tempo passa da 59.18 s a 22.99 s (Speedup +61.2%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
