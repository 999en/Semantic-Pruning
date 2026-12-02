# Benchmark RENUVER — glass_22_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_22_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_22_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_22_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 4217 | -1546 (26.8%) |
| Precision | 0.8889 | 0.8889 | +0.0000 |
| Recall | 0.3636 | 0.3636 | +0.0000 |
| F1-Score | 0.5161 | 0.5161 | +0.0000 |
| Tempo (s) | 7.27 | 5.98 | -17.7% |
| Speedup | — | +17.7% | — |
| Pruning Ratio | — | 26.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 22 | 22 |
| Celle imputate | 9 | 9 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 6 il pruning elimina 1546 regole su 5763 (26.8%). La Precision passa da 0.8889 a 0.8889, la Recall da 0.3636 a 0.3636, l'F1 da 0.5161 a 0.5161. Il tempo passa da 7.27 s a 5.98 s (Speedup +17.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
