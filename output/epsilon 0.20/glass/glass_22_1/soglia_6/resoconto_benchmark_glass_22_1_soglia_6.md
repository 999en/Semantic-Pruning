# Benchmark RENUVER — glass_22_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_22_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_22_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_22_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 5015 | -748 (13.0%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.2727 | 0.2727 | +0.0000 |
| F1-Score | 0.4286 | 0.4286 | +0.0000 |
| Tempo (s) | 7.59 | 6.83 | -9.9% |
| Speedup | — | +9.9% | — |
| Pruning Ratio | — | 13.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 22 | 22 |
| Celle imputate | 6 | 6 |
| Celle corrette | 6 | 6 |

## Lettura del risultato

A soglia 6 il pruning elimina 748 regole su 5763 (13.0%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.2727 a 0.2727, l'F1 da 0.4286 a 0.4286. Il tempo passa da 7.59 s a 6.83 s (Speedup +9.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
