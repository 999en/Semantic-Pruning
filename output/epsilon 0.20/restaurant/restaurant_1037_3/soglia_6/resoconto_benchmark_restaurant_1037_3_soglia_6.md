# Benchmark RENUVER — restaurant_1037_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 80 | -44 (35.5%) |
| Precision | 0.6400 | 0.6316 | -0.0084 |
| Recall | 0.0617 | 0.0579 | -0.0039 |
| F1-Score | 0.1126 | 0.1060 | -0.0066 |
| Tempo (s) | 44.87 | 19.51 | -56.5% |
| Speedup | — | +56.5% | — |
| Pruning Ratio | — | 35.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 100 | 95 |
| Celle corrette | 64 | 60 |

## Lettura del risultato

A soglia 6 il pruning elimina 44 regole su 124 (35.5%). La Precision passa da 0.6400 a 0.6316, la Recall da 0.0617 a 0.0579, l'F1 da 0.1126 a 0.1060. Il tempo passa da 44.87 s a 19.51 s (Speedup +56.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
