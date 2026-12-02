# Benchmark RENUVER — glass_107_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_107_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_107_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_107_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 9614 | -9133 (48.7%) |
| Precision | 0.6207 | 0.6429 | +0.0222 |
| Recall | 0.1682 | 0.1682 | +0.0000 |
| F1-Score | 0.2647 | 0.2667 | +0.0020 |
| Tempo (s) | 19.78 | 11.71 | -40.8% |
| Speedup | — | +40.8% | — |
| Pruning Ratio | — | 48.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 107 | 107 |
| Celle imputate | 29 | 28 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 12 il pruning elimina 9133 regole su 18747 (48.7%). La Precision passa da 0.6207 a 0.6429, la Recall da 0.1682 a 0.1682, l'F1 da 0.2647 a 0.2667. Il tempo passa da 19.78 s a 11.71 s (Speedup +40.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
