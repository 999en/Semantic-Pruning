# Benchmark RENUVER — glass_43_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_43_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_43_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_43_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 4289 | -1474 (25.6%) |
| Precision | 0.8333 | 0.8333 | +0.0000 |
| Recall | 0.2326 | 0.2326 | +0.0000 |
| F1-Score | 0.3636 | 0.3636 | +0.0000 |
| Tempo (s) | 10.52 | 8.45 | -19.6% |
| Speedup | — | +19.6% | — |
| Pruning Ratio | — | 25.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 43 | 43 |
| Celle imputate | 12 | 12 |
| Celle corrette | 10 | 10 |

## Lettura del risultato

A soglia 6 il pruning elimina 1474 regole su 5763 (25.6%). La Precision passa da 0.8333 a 0.8333, la Recall da 0.2326 a 0.2326, l'F1 da 0.3636 a 0.3636. Il tempo passa da 10.52 s a 8.45 s (Speedup +19.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
