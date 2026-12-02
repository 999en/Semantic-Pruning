# Benchmark RENUVER — glass_22_3, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_22_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_22_3.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_22_3_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1293 | -218 (14.4%) |
| Precision | 0.5714 | 0.5714 | +0.0000 |
| Recall | 0.1818 | 0.1818 | +0.0000 |
| F1-Score | 0.2759 | 0.2759 | +0.0000 |
| Tempo (s) | 3.36 | 2.97 | -11.6% |
| Speedup | — | +11.6% | — |
| Pruning Ratio | — | 14.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 22 | 22 |
| Celle imputate | 7 | 7 |
| Celle corrette | 4 | 4 |

## Lettura del risultato

A soglia 3 il pruning elimina 218 regole su 1511 (14.4%). La Precision passa da 0.5714 a 0.5714, la Recall da 0.1818 a 0.1818, l'F1 da 0.2759 a 0.2759. Il tempo passa da 3.36 s a 2.97 s (Speedup +11.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
