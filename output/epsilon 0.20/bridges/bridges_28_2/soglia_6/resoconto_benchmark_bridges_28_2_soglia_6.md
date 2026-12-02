# Benchmark RENUVER — bridges_28_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4749 | -632 (11.7%) |
| Precision | 0.9474 | 0.9474 | +0.0000 |
| Recall | 0.6429 | 0.6429 | +0.0000 |
| F1-Score | 0.7660 | 0.7660 | +0.0000 |
| Tempo (s) | 29.15 | 26.23 | -10.0% |
| Speedup | — | +10.0% | — |
| Pruning Ratio | — | 11.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 19 | 19 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 6 il pruning elimina 632 regole su 5381 (11.7%). La Precision passa da 0.9474 a 0.9474, la Recall da 0.6429 a 0.6429, l'F1 da 0.7660 a 0.7660. Il tempo passa da 29.15 s a 26.23 s (Speedup +10.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
