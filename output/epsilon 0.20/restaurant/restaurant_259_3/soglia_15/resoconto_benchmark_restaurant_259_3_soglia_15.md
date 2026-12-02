# Benchmark RENUVER — restaurant_259_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1267 | -694 (35.4%) |
| Precision | 0.3494 | 0.3571 | +0.0077 |
| Recall | 0.1120 | 0.1158 | +0.0039 |
| F1-Score | 0.1696 | 0.1749 | +0.0053 |
| Tempo (s) | 1196.12 | 752.35 | -37.1% |
| Speedup | — | +37.1% | — |
| Pruning Ratio | — | 35.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 83 | 84 |
| Celle corrette | 29 | 30 |

## Lettura del risultato

A soglia 15 il pruning elimina 694 regole su 1961 (35.4%). La Precision passa da 0.3494 a 0.3571, la Recall da 0.1120 a 0.1158, l'F1 da 0.1696 a 0.1749. Il tempo passa da 1196.12 s a 752.35 s (Speedup +37.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
