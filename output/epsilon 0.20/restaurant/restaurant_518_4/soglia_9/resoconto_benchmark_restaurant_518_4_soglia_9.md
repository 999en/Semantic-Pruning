# Benchmark RENUVER — restaurant_518_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 326 | -119 (26.7%) |
| Precision | 0.8706 | 0.8780 | +0.0075 |
| Recall | 0.1429 | 0.1390 | -0.0039 |
| F1-Score | 0.2454 | 0.2400 | -0.0054 |
| Tempo (s) | 126.23 | 66.34 | -47.4% |
| Speedup | — | +47.4% | — |
| Pruning Ratio | — | 26.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 85 | 82 |
| Celle corrette | 74 | 72 |

## Lettura del risultato

A soglia 9 il pruning elimina 119 regole su 445 (26.7%). La Precision passa da 0.8706 a 0.8780, la Recall da 0.1429 a 0.1390, l'F1 da 0.2454 a 0.2400. Il tempo passa da 126.23 s a 66.34 s (Speedup +47.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
