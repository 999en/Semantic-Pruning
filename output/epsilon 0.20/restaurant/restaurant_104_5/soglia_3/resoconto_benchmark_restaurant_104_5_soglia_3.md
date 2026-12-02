# Benchmark RENUVER — restaurant_104_5, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_5.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_5_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 17 | -8 (32.0%) |
| Precision | 0.8750 | 0.8750 | +0.0000 |
| Recall | 0.0673 | 0.0673 | +0.0000 |
| F1-Score | 0.1250 | 0.1250 | +0.0000 |
| Tempo (s) | 9.12 | 7.05 | -22.7% |
| Speedup | — | +22.7% | — |
| Pruning Ratio | — | 32.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 8 | 8 |
| Celle corrette | 7 | 7 |

## Lettura del risultato

A soglia 3 il pruning elimina 8 regole su 25 (32.0%). La Precision passa da 0.8750 a 0.8750, la Recall da 0.0673 a 0.0673, l'F1 da 0.1250 a 0.1250. Il tempo passa da 9.12 s a 7.05 s (Speedup +22.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
