# Benchmark RENUVER — glass_86_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_86_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 9562 | -9185 (49.0%) |
| Precision | 0.5357 | 0.5357 | +0.0000 |
| Recall | 0.1744 | 0.1744 | +0.0000 |
| F1-Score | 0.2632 | 0.2632 | +0.0000 |
| Tempo (s) | 19.83 | 12.70 | -36.0% |
| Speedup | — | +36.0% | — |
| Pruning Ratio | — | 49.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 28 | 28 |
| Celle corrette | 15 | 15 |

## Lettura del risultato

A soglia 12 il pruning elimina 9185 regole su 18747 (49.0%). La Precision passa da 0.5357 a 0.5357, la Recall da 0.1744 a 0.1744, l'F1 da 0.2632 a 0.2632. Il tempo passa da 19.83 s a 12.70 s (Speedup +36.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
