# Benchmark RENUVER — glass_86_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_9_glass.csv`
- RFD potate: `rfd_potate_glass_86_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 11648 | 5733 | -5915 (50.8%) |
| Precision | 0.6667 | 0.6667 | +0.0000 |
| Recall | 0.2093 | 0.2093 | +0.0000 |
| F1-Score | 0.3186 | 0.3186 | +0.0000 |
| Tempo (s) | 12.98 | 7.84 | -39.6% |
| Speedup | — | +39.6% | — |
| Pruning Ratio | — | 50.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 27 | 27 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 9 il pruning elimina 5915 regole su 11648 (50.8%). La Precision passa da 0.6667 a 0.6667, la Recall da 0.2093 a 0.2093, l'F1 da 0.3186 a 0.3186. Il tempo passa da 12.98 s a 7.84 s (Speedup +39.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
