# Benchmark RENUVER — restaurant_1037_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 84 | -40 (32.3%) |
| Precision | 0.7475 | 0.7423 | -0.0052 |
| Recall | 0.0714 | 0.0694 | -0.0019 |
| F1-Score | 0.1303 | 0.1270 | -0.0033 |
| Tempo (s) | 44.94 | 17.31 | -61.5% |
| Speedup | — | +61.5% | — |
| Pruning Ratio | — | 32.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 99 | 97 |
| Celle corrette | 74 | 72 |

## Lettura del risultato

A soglia 6 il pruning elimina 40 regole su 124 (32.3%). La Precision passa da 0.7475 a 0.7423, la Recall da 0.0714 a 0.0694, l'F1 da 0.1303 a 0.1270. Il tempo passa da 44.94 s a 17.31 s (Speedup +61.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
