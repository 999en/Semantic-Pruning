# Benchmark RENUVER — glass_22_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_22_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_22_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_9_glass.csv`
- RFD potate: `rfd_potate_glass_22_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 11648 | 7260 | -4388 (37.7%) |
| Precision | 0.5714 | 0.5714 | +0.0000 |
| Recall | 0.1818 | 0.1818 | +0.0000 |
| F1-Score | 0.2759 | 0.2759 | +0.0000 |
| Tempo (s) | 10.85 | 7.93 | -26.9% |
| Speedup | — | +26.9% | — |
| Pruning Ratio | — | 37.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 22 | 22 |
| Celle imputate | 7 | 7 |
| Celle corrette | 4 | 4 |

## Lettura del risultato

A soglia 9 il pruning elimina 4388 regole su 11648 (37.7%). La Precision passa da 0.5714 a 0.5714, la Recall da 0.1818 a 0.1818, l'F1 da 0.2759 a 0.2759. Il tempo passa da 10.85 s a 7.93 s (Speedup +26.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
