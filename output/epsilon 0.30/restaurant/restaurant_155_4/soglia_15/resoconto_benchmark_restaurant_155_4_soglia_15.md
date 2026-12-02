# Benchmark RENUVER — restaurant_155_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1204 | -757 (38.6%) |
| Precision | 0.2364 | 0.2500 | +0.0136 |
| Recall | 0.0839 | 0.0903 | +0.0065 |
| F1-Score | 0.1238 | 0.1327 | +0.0089 |
| Tempo (s) | 1627.51 | 952.00 | -41.5% |
| Speedup | — | +41.5% | — |
| Pruning Ratio | — | 38.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 55 | 56 |
| Celle corrette | 13 | 14 |

## Lettura del risultato

A soglia 15 il pruning elimina 757 regole su 1961 (38.6%). La Precision passa da 0.2364 a 0.2500, la Recall da 0.0839 a 0.0903, l'F1 da 0.1238 a 0.1327. Il tempo passa da 1627.51 s a 952.00 s (Speedup +41.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
