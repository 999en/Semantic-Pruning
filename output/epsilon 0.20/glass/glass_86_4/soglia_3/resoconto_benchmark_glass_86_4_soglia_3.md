# Benchmark RENUVER — glass_86_4, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_4.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_86_4_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1152 | -359 (23.8%) |
| Precision | 0.6400 | 0.6250 | -0.0150 |
| Recall | 0.1860 | 0.1744 | -0.0116 |
| F1-Score | 0.2883 | 0.2727 | -0.0156 |
| Tempo (s) | 3.88 | 2.99 | -23.0% |
| Speedup | — | +23.0% | — |
| Pruning Ratio | — | 23.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 25 | 24 |
| Celle corrette | 16 | 15 |

## Lettura del risultato

A soglia 3 il pruning elimina 359 regole su 1511 (23.8%). La Precision passa da 0.6400 a 0.6250, la Recall da 0.1860 a 0.1744, l'F1 da 0.2883 a 0.2727. Il tempo passa da 3.88 s a 2.99 s (Speedup +23.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
