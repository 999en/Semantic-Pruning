# Benchmark RENUVER — restaurant_259_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1238 | -723 (36.9%) |
| Precision | 0.2738 | 0.2558 | -0.0180 |
| Recall | 0.0888 | 0.0849 | -0.0039 |
| F1-Score | 0.1341 | 0.1275 | -0.0066 |
| Tempo (s) | 944.69 | 632.61 | -33.0% |
| Speedup | — | +33.0% | — |
| Pruning Ratio | — | 36.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 84 | 86 |
| Celle corrette | 23 | 22 |

## Lettura del risultato

A soglia 15 il pruning elimina 723 regole su 1961 (36.9%). La Precision passa da 0.2738 a 0.2558, la Recall da 0.0888 a 0.0849, l'F1 da 0.1341 a 0.1275. Il tempo passa da 944.69 s a 632.61 s (Speedup +33.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
