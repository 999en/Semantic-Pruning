# Benchmark RENUVER — glass_43_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_43_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_43_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_43_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 3357 | -2406 (41.7%) |
| Precision | 0.6875 | 0.6875 | +0.0000 |
| Recall | 0.2558 | 0.2558 | +0.0000 |
| F1-Score | 0.3729 | 0.3729 | +0.0000 |
| Tempo (s) | 21.11 | 16.08 | -23.8% |
| Speedup | — | +23.8% | — |
| Pruning Ratio | — | 41.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 43 | 43 |
| Celle imputate | 16 | 16 |
| Celle corrette | 11 | 11 |

## Lettura del risultato

A soglia 6 il pruning elimina 2406 regole su 5763 (41.7%). La Precision passa da 0.6875 a 0.6875, la Recall da 0.2558 a 0.2558, l'F1 da 0.3729 a 0.3729. Il tempo passa da 21.11 s a 16.08 s (Speedup +23.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
