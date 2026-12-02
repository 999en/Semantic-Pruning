# Benchmark RENUVER — glass_86_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_15_glass.csv`
- RFD potate: `rfd_potate_glass_86_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 27445 | 13940 | -13505 (49.2%) |
| Precision | 0.3478 | 0.3478 | +0.0000 |
| Recall | 0.0930 | 0.0930 | +0.0000 |
| F1-Score | 0.1468 | 0.1468 | +0.0000 |
| Tempo (s) | 25.41 | 14.27 | -43.9% |
| Speedup | — | +43.9% | — |
| Pruning Ratio | — | 49.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 23 | 23 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 15 il pruning elimina 13505 regole su 27445 (49.2%). La Precision passa da 0.3478 a 0.3478, la Recall da 0.0930 a 0.0930, l'F1 da 0.1468 a 0.1468. Il tempo passa da 25.41 s a 14.27 s (Speedup +43.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
