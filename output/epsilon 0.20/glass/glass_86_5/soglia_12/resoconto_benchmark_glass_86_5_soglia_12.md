# Benchmark RENUVER — glass_86_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_86_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 8511 | -10236 (54.6%) |
| Precision | 0.6667 | 0.6667 | +0.0000 |
| Recall | 0.2093 | 0.2093 | +0.0000 |
| F1-Score | 0.3186 | 0.3186 | +0.0000 |
| Tempo (s) | 17.39 | 10.02 | -42.4% |
| Speedup | — | +42.4% | — |
| Pruning Ratio | — | 54.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 27 | 27 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 12 il pruning elimina 10236 regole su 18747 (54.6%). La Precision passa da 0.6667 a 0.6667, la Recall da 0.2093 a 0.2093, l'F1 da 0.3186 a 0.3186. Il tempo passa da 17.39 s a 10.02 s (Speedup +42.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
