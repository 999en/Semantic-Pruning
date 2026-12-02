# Benchmark RENUVER — restaurant_104_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1065 | -896 (45.7%) |
| Precision | 0.4634 | 0.4634 | +0.0000 |
| Recall | 0.1827 | 0.1827 | +0.0000 |
| F1-Score | 0.2621 | 0.2621 | +0.0000 |
| Tempo (s) | 639.40 | 345.50 | -46.0% |
| Speedup | — | +46.0% | — |
| Pruning Ratio | — | 45.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 41 | 41 |
| Celle corrette | 19 | 19 |

## Lettura del risultato

A soglia 15 il pruning elimina 896 regole su 1961 (45.7%). La Precision passa da 0.4634 a 0.4634, la Recall da 0.1827 a 0.1827, l'F1 da 0.2621 a 0.2621. Il tempo passa da 639.40 s a 345.50 s (Speedup +46.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
