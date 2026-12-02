# Benchmark RENUVER — glass_86_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_86_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 3078 | -2685 (46.6%) |
| Precision | 0.6667 | 0.6667 | +0.0000 |
| Recall | 0.2093 | 0.2093 | +0.0000 |
| F1-Score | 0.3186 | 0.3186 | +0.0000 |
| Tempo (s) | 8.21 | 5.27 | -35.7% |
| Speedup | — | +35.7% | — |
| Pruning Ratio | — | 46.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 27 | 27 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 6 il pruning elimina 2685 regole su 5763 (46.6%). La Precision passa da 0.6667 a 0.6667, la Recall da 0.2093 a 0.2093, l'F1 da 0.3186 a 0.3186. Il tempo passa da 8.21 s a 5.27 s (Speedup +35.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
