# Benchmark RENUVER — glass_22_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_22_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_22_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_22_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 15256 | -3491 (18.6%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.2727 | 0.2727 | +0.0000 |
| F1-Score | 0.4286 | 0.4286 | +0.0000 |
| Tempo (s) | 14.43 | 12.76 | -11.6% |
| Speedup | — | +11.6% | — |
| Pruning Ratio | — | 18.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 22 | 22 |
| Celle imputate | 6 | 6 |
| Celle corrette | 6 | 6 |

## Lettura del risultato

A soglia 12 il pruning elimina 3491 regole su 18747 (18.6%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.2727 a 0.2727, l'F1 da 0.4286 a 0.4286. Il tempo passa da 14.43 s a 12.76 s (Speedup +11.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
