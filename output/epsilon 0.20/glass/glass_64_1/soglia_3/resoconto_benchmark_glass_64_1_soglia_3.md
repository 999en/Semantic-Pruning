# Benchmark RENUVER — glass_64_1, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_1.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_64_1_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1112 | -399 (26.4%) |
| Precision | 0.4118 | 0.4118 | +0.0000 |
| Recall | 0.1094 | 0.1094 | +0.0000 |
| F1-Score | 0.1728 | 0.1728 | +0.0000 |
| Tempo (s) | 3.68 | 3.24 | -12.1% |
| Speedup | — | +12.1% | — |
| Pruning Ratio | — | 26.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 17 | 17 |
| Celle corrette | 7 | 7 |

## Lettura del risultato

A soglia 3 il pruning elimina 399 regole su 1511 (26.4%). La Precision passa da 0.4118 a 0.4118, la Recall da 0.1094 a 0.1094, l'F1 da 0.1728 a 0.1728. Il tempo passa da 3.68 s a 3.24 s (Speedup +12.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
