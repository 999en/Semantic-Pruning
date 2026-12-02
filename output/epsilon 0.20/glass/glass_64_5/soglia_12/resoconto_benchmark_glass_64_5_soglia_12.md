# Benchmark RENUVER — glass_64_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_64_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 13279 | -5468 (29.2%) |
| Precision | 0.9091 | 0.9091 | +0.0000 |
| Recall | 0.1562 | 0.1562 | +0.0000 |
| F1-Score | 0.2667 | 0.2667 | +0.0000 |
| Tempo (s) | 14.76 | 11.67 | -20.9% |
| Speedup | — | +20.9% | — |
| Pruning Ratio | — | 29.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 11 | 11 |
| Celle corrette | 10 | 10 |

## Lettura del risultato

A soglia 12 il pruning elimina 5468 regole su 18747 (29.2%). La Precision passa da 0.9091 a 0.9091, la Recall da 0.1562 a 0.1562, l'F1 da 0.2667 a 0.2667. Il tempo passa da 14.76 s a 11.67 s (Speedup +20.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
