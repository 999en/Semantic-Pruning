# Benchmark RENUVER — restaurant_259_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 87 | -37 (29.8%) |
| Precision | 0.8333 | 0.8250 | -0.0083 |
| Recall | 0.1351 | 0.1274 | -0.0077 |
| F1-Score | 0.2326 | 0.2207 | -0.0118 |
| Tempo (s) | 55.33 | 30.13 | -45.5% |
| Speedup | — | +45.5% | — |
| Pruning Ratio | — | 29.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 42 | 40 |
| Celle corrette | 35 | 33 |

## Lettura del risultato

A soglia 6 il pruning elimina 37 regole su 124 (29.8%). La Precision passa da 0.8333 a 0.8250, la Recall da 0.1351 a 0.1274, l'F1 da 0.2326 a 0.2207. Il tempo passa da 55.33 s a 30.13 s (Speedup +45.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
