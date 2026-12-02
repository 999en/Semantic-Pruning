# Benchmark RENUVER — restaurant_155_3, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_3.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_3_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 20 | -5 (20.0%) |
| Precision | 0.9167 | 0.9091 | -0.0076 |
| Recall | 0.0710 | 0.0645 | -0.0065 |
| F1-Score | 0.1317 | 0.1205 | -0.0113 |
| Tempo (s) | 8.45 | 6.81 | -19.4% |
| Speedup | — | +19.4% | — |
| Pruning Ratio | — | 20.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 12 | 11 |
| Celle corrette | 11 | 10 |

## Lettura del risultato

A soglia 3 il pruning elimina 5 regole su 25 (20.0%). La Precision passa da 0.9167 a 0.9091, la Recall da 0.0710 a 0.0645, l'F1 da 0.1317 a 0.1205. Il tempo passa da 8.45 s a 6.81 s (Speedup +19.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
