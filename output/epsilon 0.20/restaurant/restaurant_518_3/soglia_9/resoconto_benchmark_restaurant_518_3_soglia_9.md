# Benchmark RENUVER — restaurant_518_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 286 | -159 (35.7%) |
| Precision | 0.7778 | 0.7805 | +0.0027 |
| Recall | 0.1216 | 0.1236 | +0.0019 |
| F1-Score | 0.2104 | 0.2133 | +0.0030 |
| Tempo (s) | 156.69 | 66.38 | -57.6% |
| Speedup | — | +57.6% | — |
| Pruning Ratio | — | 35.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 81 | 82 |
| Celle corrette | 63 | 64 |

## Lettura del risultato

A soglia 9 il pruning elimina 159 regole su 445 (35.7%). La Precision passa da 0.7778 a 0.7805, la Recall da 0.1216 a 0.1236, l'F1 da 0.2104 a 0.2133. Il tempo passa da 156.69 s a 66.38 s (Speedup +57.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
