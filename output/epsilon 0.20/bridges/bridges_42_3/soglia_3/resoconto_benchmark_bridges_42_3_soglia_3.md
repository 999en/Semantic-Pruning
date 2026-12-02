# Benchmark RENUVER — bridges_42_3, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_3.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_3_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1398 | -432 (23.6%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.5238 | 0.5238 | +0.0000 |
| F1-Score | 0.6875 | 0.6875 | +0.0000 |
| Tempo (s) | 11.23 | 7.86 | -30.0% |
| Speedup | — | +30.0% | — |
| Pruning Ratio | — | 23.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 22 | 22 |
| Celle corrette | 22 | 22 |

## Lettura del risultato

A soglia 3 il pruning elimina 432 regole su 1830 (23.6%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.5238 a 0.5238, l'F1 da 0.6875 a 0.6875. Il tempo passa da 11.23 s a 7.86 s (Speedup +30.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
