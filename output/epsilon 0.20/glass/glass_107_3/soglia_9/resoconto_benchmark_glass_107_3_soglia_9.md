# Benchmark RENUVER — glass_107_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_107_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_107_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_9_glass.csv`
- RFD potate: `rfd_potate_glass_107_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 11648 | 7359 | -4289 (36.8%) |
| Precision | 0.6316 | 0.6316 | +0.0000 |
| Recall | 0.1121 | 0.1121 | +0.0000 |
| F1-Score | 0.1905 | 0.1905 | +0.0000 |
| Tempo (s) | 13.66 | 10.52 | -23.0% |
| Speedup | — | +23.0% | — |
| Pruning Ratio | — | 36.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 107 | 107 |
| Celle imputate | 19 | 19 |
| Celle corrette | 12 | 12 |

## Lettura del risultato

A soglia 9 il pruning elimina 4289 regole su 11648 (36.8%). La Precision passa da 0.6316 a 0.6316, la Recall da 0.1121 a 0.1121, l'F1 da 0.1905 a 0.1905. Il tempo passa da 13.66 s a 10.52 s (Speedup +23.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
