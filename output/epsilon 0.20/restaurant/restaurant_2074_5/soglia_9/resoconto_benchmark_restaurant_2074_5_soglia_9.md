# Benchmark RENUVER — restaurant_2074_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 207 | -238 (53.5%) |
| Precision | 0.5315 | 0.5133 | -0.0183 |
| Recall | 0.0284 | 0.0280 | -0.0005 |
| F1-Score | 0.0540 | 0.0530 | -0.0010 |
| Tempo (s) | 104.80 | 59.02 | -43.7% |
| Speedup | — | +43.7% | — |
| Pruning Ratio | — | 53.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 111 | 113 |
| Celle corrette | 59 | 58 |

## Lettura del risultato

A soglia 9 il pruning elimina 238 regole su 445 (53.5%). La Precision passa da 0.5315 a 0.5133, la Recall da 0.0284 a 0.0280, l'F1 da 0.0540 a 0.0530. Il tempo passa da 104.80 s a 59.02 s (Speedup +43.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
