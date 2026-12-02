# Benchmark RENUVER — bridges_56_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 3862 | -1519 (28.2%) |
| Precision | 0.8462 | 0.8462 | +0.0000 |
| Recall | 0.5893 | 0.5893 | +0.0000 |
| F1-Score | 0.6947 | 0.6947 | +0.0000 |
| Tempo (s) | 44.33 | 34.47 | -22.2% |
| Speedup | — | +22.2% | — |
| Pruning Ratio | — | 28.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 39 | 39 |
| Celle corrette | 33 | 33 |

## Lettura del risultato

A soglia 6 il pruning elimina 1519 regole su 5381 (28.2%). La Precision passa da 0.8462 a 0.8462, la Recall da 0.5893 a 0.5893, l'F1 da 0.6947 a 0.6947. Il tempo passa da 44.33 s a 34.47 s (Speedup +22.2%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
