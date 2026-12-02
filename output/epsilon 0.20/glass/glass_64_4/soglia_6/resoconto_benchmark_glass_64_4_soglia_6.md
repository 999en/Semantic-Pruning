# Benchmark RENUVER — glass_64_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_64_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 3465 | -2298 (39.9%) |
| Precision | 0.5882 | 0.5882 | +0.0000 |
| Recall | 0.1562 | 0.1562 | +0.0000 |
| F1-Score | 0.2469 | 0.2469 | +0.0000 |
| Tempo (s) | 8.52 | 5.75 | -32.5% |
| Speedup | — | +32.5% | — |
| Pruning Ratio | — | 39.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 17 | 17 |
| Celle corrette | 10 | 10 |

## Lettura del risultato

A soglia 6 il pruning elimina 2298 regole su 5763 (39.9%). La Precision passa da 0.5882 a 0.5882, la Recall da 0.1562 a 0.1562, l'F1 da 0.2469 a 0.2469. Il tempo passa da 8.52 s a 5.75 s (Speedup +32.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
