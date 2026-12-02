# Benchmark RENUVER — glass_43_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_43_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_43_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_15_glass.csv`
- RFD potate: `rfd_potate_glass_43_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 27445 | 10956 | -16489 (60.1%) |
| Precision | 0.6000 | 0.5333 | -0.0667 |
| Recall | 0.2093 | 0.1860 | -0.0233 |
| F1-Score | 0.3103 | 0.2759 | -0.0345 |
| Tempo (s) | 21.75 | 15.38 | -29.3% |
| Speedup | — | +29.3% | — |
| Pruning Ratio | — | 60.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 43 | 43 |
| Celle imputate | 15 | 15 |
| Celle corrette | 9 | 8 |

## Lettura del risultato

A soglia 15 il pruning elimina 16489 regole su 27445 (60.1%). La Precision passa da 0.6000 a 0.5333, la Recall da 0.2093 a 0.1860, l'F1 da 0.3103 a 0.2759. Il tempo passa da 21.75 s a 15.38 s (Speedup +29.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
