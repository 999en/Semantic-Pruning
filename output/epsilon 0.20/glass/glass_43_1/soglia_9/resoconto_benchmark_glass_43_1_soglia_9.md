# Benchmark RENUVER — glass_43_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_43_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_43_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_9_glass.csv`
- RFD potate: `rfd_potate_glass_43_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 11648 | 7062 | -4586 (39.4%) |
| Precision | 0.8235 | 0.8235 | +0.0000 |
| Recall | 0.3256 | 0.3256 | +0.0000 |
| F1-Score | 0.4667 | 0.4667 | +0.0000 |
| Tempo (s) | 11.27 | 9.06 | -19.6% |
| Speedup | — | +19.6% | — |
| Pruning Ratio | — | 39.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 43 | 43 |
| Celle imputate | 17 | 17 |
| Celle corrette | 14 | 14 |

## Lettura del risultato

A soglia 9 il pruning elimina 4586 regole su 11648 (39.4%). La Precision passa da 0.8235 a 0.8235, la Recall da 0.3256 a 0.3256, l'F1 da 0.4667 a 0.4667. Il tempo passa da 11.27 s a 9.06 s (Speedup +19.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
