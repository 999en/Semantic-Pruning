# Benchmark RENUVER — restaurant_1037_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1275 | -686 (35.0%) |
| Precision | 0.4743 | 0.4704 | -0.0038 |
| Recall | 0.1688 | 0.1688 | +0.0000 |
| F1-Score | 0.2489 | 0.2484 | -0.0005 |
| Tempo (s) | 2356.58 | 1496.75 | -36.5% |
| Speedup | — | +36.5% | — |
| Pruning Ratio | — | 35.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 369 | 372 |
| Celle corrette | 175 | 175 |

## Lettura del risultato

A soglia 15 il pruning elimina 686 regole su 1961 (35.0%). La Precision passa da 0.4743 a 0.4704, la Recall da 0.1688 a 0.1688, l'F1 da 0.2489 a 0.2484. Il tempo passa da 2356.58 s a 1496.75 s (Speedup +36.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
