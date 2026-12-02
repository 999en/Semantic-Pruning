# Benchmark RENUVER — glass_86_5, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_5.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_86_5_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1002 | -509 (33.7%) |
| Precision | 0.6923 | 0.6923 | +0.0000 |
| Recall | 0.2093 | 0.2093 | +0.0000 |
| F1-Score | 0.3214 | 0.3214 | +0.0000 |
| Tempo (s) | 3.54 | 2.55 | -27.9% |
| Speedup | — | +27.9% | — |
| Pruning Ratio | — | 33.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 26 | 26 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 3 il pruning elimina 509 regole su 1511 (33.7%). La Precision passa da 0.6923 a 0.6923, la Recall da 0.2093 a 0.2093, l'F1 da 0.3214 a 0.3214. Il tempo passa da 3.54 s a 2.55 s (Speedup +27.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
