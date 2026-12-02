# Benchmark RENUVER — glass_86_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_15_glass.csv`
- RFD potate: `rfd_potate_glass_86_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 27445 | 12882 | -14563 (53.1%) |
| Precision | 0.5172 | 0.5172 | +0.0000 |
| Recall | 0.1744 | 0.1744 | +0.0000 |
| F1-Score | 0.2609 | 0.2609 | +0.0000 |
| Tempo (s) | 24.75 | 14.67 | -40.7% |
| Speedup | — | +40.7% | — |
| Pruning Ratio | — | 53.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 29 | 29 |
| Celle corrette | 15 | 15 |

## Lettura del risultato

A soglia 15 il pruning elimina 14563 regole su 27445 (53.1%). La Precision passa da 0.5172 a 0.5172, la Recall da 0.1744 a 0.1744, l'F1 da 0.2609 a 0.2609. Il tempo passa da 24.75 s a 14.67 s (Speedup +40.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
