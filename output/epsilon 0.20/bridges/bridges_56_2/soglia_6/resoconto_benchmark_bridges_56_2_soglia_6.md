# Benchmark RENUVER — bridges_56_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 3784 | -1597 (29.7%) |
| Precision | 0.9667 | 0.9667 | +0.0000 |
| Recall | 0.5179 | 0.5179 | +0.0000 |
| F1-Score | 0.6744 | 0.6744 | +0.0000 |
| Tempo (s) | 39.12 | 28.16 | -28.0% |
| Speedup | — | +28.0% | — |
| Pruning Ratio | — | 29.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 30 | 30 |
| Celle corrette | 29 | 29 |

## Lettura del risultato

A soglia 6 il pruning elimina 1597 regole su 5381 (29.7%). La Precision passa da 0.9667 a 0.9667, la Recall da 0.5179 a 0.5179, l'F1 da 0.6744 a 0.6744. Il tempo passa da 39.12 s a 28.16 s (Speedup +28.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
