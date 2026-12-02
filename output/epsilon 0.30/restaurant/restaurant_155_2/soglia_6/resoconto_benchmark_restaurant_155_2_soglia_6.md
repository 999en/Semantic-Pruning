# Benchmark RENUVER — restaurant_155_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 46 | -78 (62.9%) |
| Precision | 0.7308 | 0.6087 | -0.1221 |
| Recall | 0.1226 | 0.0903 | -0.0323 |
| F1-Score | 0.2099 | 0.1573 | -0.0526 |
| Tempo (s) | 62.56 | 26.44 | -57.7% |
| Speedup | — | +57.7% | — |
| Pruning Ratio | — | 62.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 26 | 23 |
| Celle corrette | 19 | 14 |

## Lettura del risultato

A soglia 6 il pruning elimina 78 regole su 124 (62.9%). La Precision passa da 0.7308 a 0.6087, la Recall da 0.1226 a 0.0903, l'F1 da 0.2099 a 0.1573. Il tempo passa da 62.56 s a 26.44 s (Speedup +57.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
