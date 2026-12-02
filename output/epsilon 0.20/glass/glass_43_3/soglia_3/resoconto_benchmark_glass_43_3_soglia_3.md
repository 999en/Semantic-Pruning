# Benchmark RENUVER — glass_43_3, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_43_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_43_3.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_43_3_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1313 | -198 (13.1%) |
| Precision | 0.8333 | 0.8333 | +0.0000 |
| Recall | 0.2326 | 0.2326 | +0.0000 |
| F1-Score | 0.3636 | 0.3636 | +0.0000 |
| Tempo (s) | 3.82 | 3.04 | -20.6% |
| Speedup | — | +20.6% | — |
| Pruning Ratio | — | 13.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 43 | 43 |
| Celle imputate | 12 | 12 |
| Celle corrette | 10 | 10 |

## Lettura del risultato

A soglia 3 il pruning elimina 198 regole su 1511 (13.1%). La Precision passa da 0.8333 a 0.8333, la Recall da 0.2326 a 0.2326, l'F1 da 0.3636 a 0.3636. Il tempo passa da 3.82 s a 3.04 s (Speedup +20.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
