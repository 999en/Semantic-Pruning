# Benchmark RENUVER — restaurant_104_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1182 | -779 (39.7%) |
| Precision | 0.4898 | 0.4600 | -0.0298 |
| Recall | 0.2308 | 0.2212 | -0.0096 |
| F1-Score | 0.3137 | 0.2987 | -0.0150 |
| Tempo (s) | 553.79 | 286.06 | -48.3% |
| Speedup | — | +48.3% | — |
| Pruning Ratio | — | 39.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 49 | 50 |
| Celle corrette | 24 | 23 |

## Lettura del risultato

A soglia 15 il pruning elimina 779 regole su 1961 (39.7%). La Precision passa da 0.4898 a 0.4600, la Recall da 0.2308 a 0.2212, l'F1 da 0.3137 a 0.2987. Il tempo passa da 553.79 s a 286.06 s (Speedup +48.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
