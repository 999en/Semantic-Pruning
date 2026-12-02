# Benchmark RENUVER — glass_64_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_9_glass.csv`
- RFD potate: `rfd_potate_glass_64_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 11648 | 6403 | -5245 (45.0%) |
| Precision | 0.5882 | 0.5882 | +0.0000 |
| Recall | 0.1562 | 0.1562 | +0.0000 |
| F1-Score | 0.2469 | 0.2469 | +0.0000 |
| Tempo (s) | 12.66 | 7.49 | -40.9% |
| Speedup | — | +40.9% | — |
| Pruning Ratio | — | 45.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 17 | 17 |
| Celle corrette | 10 | 10 |

## Lettura del risultato

A soglia 9 il pruning elimina 5245 regole su 11648 (45.0%). La Precision passa da 0.5882 a 0.5882, la Recall da 0.1562 a 0.1562, l'F1 da 0.2469 a 0.2469. Il tempo passa da 12.66 s a 7.49 s (Speedup +40.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
