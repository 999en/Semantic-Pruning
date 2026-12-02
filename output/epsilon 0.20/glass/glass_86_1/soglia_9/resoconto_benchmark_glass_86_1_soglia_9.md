# Benchmark RENUVER — glass_86_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_9_glass.csv`
- RFD potate: `rfd_potate_glass_86_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 11648 | 7027 | -4621 (39.7%) |
| Precision | 0.3478 | 0.3478 | +0.0000 |
| Recall | 0.0930 | 0.0930 | +0.0000 |
| F1-Score | 0.1468 | 0.1468 | +0.0000 |
| Tempo (s) | 15.17 | 9.68 | -36.2% |
| Speedup | — | +36.2% | — |
| Pruning Ratio | — | 39.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 23 | 23 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 9 il pruning elimina 4621 regole su 11648 (39.7%). La Precision passa da 0.3478 a 0.3478, la Recall da 0.0930 a 0.0930, l'F1 da 0.1468 a 0.1468. Il tempo passa da 15.17 s a 9.68 s (Speedup +36.2%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
