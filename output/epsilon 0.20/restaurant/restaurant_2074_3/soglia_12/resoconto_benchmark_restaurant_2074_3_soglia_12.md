# Benchmark RENUVER — restaurant_2074_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 877 | -385 (30.5%) |
| Precision | 0.6412 | 0.6446 | +0.0034 |
| Recall | 0.1172 | 0.1172 | +0.0000 |
| F1-Score | 0.1981 | 0.1983 | +0.0002 |
| Tempo (s) | 1092.72 | 1118.67 | +2.4% |
| Speedup | — | -2.4% | — |
| Pruning Ratio | — | 30.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 379 | 377 |
| Celle corrette | 243 | 243 |

## Lettura del risultato

A soglia 12 il pruning elimina 385 regole su 1262 (30.5%). La Precision passa da 0.6412 a 0.6446, la Recall da 0.1172 a 0.1172, l'F1 da 0.1981 a 0.1983. Il tempo passa da 1092.72 s a 1118.67 s (Speedup -2.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
