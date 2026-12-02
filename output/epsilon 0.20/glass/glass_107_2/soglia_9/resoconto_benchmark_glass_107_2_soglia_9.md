# Benchmark RENUVER — glass_107_2, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_107_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_107_2.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_9_glass.csv`
- RFD potate: `rfd_potate_glass_107_2_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 11648 | 6610 | -5038 (43.3%) |
| Precision | 0.6429 | 0.6429 | +0.0000 |
| Recall | 0.1682 | 0.1682 | +0.0000 |
| F1-Score | 0.2667 | 0.2667 | +0.0000 |
| Tempo (s) | 13.30 | 8.60 | -35.3% |
| Speedup | — | +35.3% | — |
| Pruning Ratio | — | 43.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 107 | 107 |
| Celle imputate | 28 | 28 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 9 il pruning elimina 5038 regole su 11648 (43.3%). La Precision passa da 0.6429 a 0.6429, la Recall da 0.1682 a 0.1682, l'F1 da 0.2667 a 0.2667. Il tempo passa da 13.30 s a 8.60 s (Speedup +35.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
