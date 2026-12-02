# Benchmark RENUVER — restaurant_155_2, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_2.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_2_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 206 | -239 (53.7%) |
| Precision | 0.7812 | 0.7812 | +0.0000 |
| Recall | 0.1613 | 0.1613 | +0.0000 |
| F1-Score | 0.2674 | 0.2674 | +0.0000 |
| Tempo (s) | 89.89 | 28.46 | -68.3% |
| Speedup | — | +68.3% | — |
| Pruning Ratio | — | 53.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 32 | 32 |
| Celle corrette | 25 | 25 |

## Lettura del risultato

A soglia 9 il pruning elimina 239 regole su 445 (53.7%). La Precision passa da 0.7812 a 0.7812, la Recall da 0.1613 a 0.1613, l'F1 da 0.2674 a 0.2674. Il tempo passa da 89.89 s a 28.46 s (Speedup +68.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
