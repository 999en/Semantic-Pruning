# Benchmark RENUVER — glass_22_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_22_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_22_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_15_glass.csv`
- RFD potate: `rfd_potate_glass_22_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 27445 | 15459 | -11986 (43.7%) |
| Precision | 0.8889 | 0.8889 | +0.0000 |
| Recall | 0.3636 | 0.3636 | +0.0000 |
| F1-Score | 0.5161 | 0.5161 | +0.0000 |
| Tempo (s) | 14.70 | 11.02 | -25.1% |
| Speedup | — | +25.1% | — |
| Pruning Ratio | — | 43.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 22 | 22 |
| Celle imputate | 9 | 9 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 15 il pruning elimina 11986 regole su 27445 (43.7%). La Precision passa da 0.8889 a 0.8889, la Recall da 0.3636 a 0.3636, l'F1 da 0.5161 a 0.5161. Il tempo passa da 14.70 s a 11.02 s (Speedup +25.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
