# Benchmark RENUVER — bridges_14_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_14_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_14_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_14_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 8225 | -736 (8.2%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.3571 | 0.3571 | +0.0000 |
| F1-Score | 0.5263 | 0.5263 | +0.0000 |
| Tempo (s) | 33.54 | 30.84 | -8.1% |
| Speedup | — | +8.1% | — |
| Pruning Ratio | — | 8.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 14 | 14 |
| Celle imputate | 5 | 5 |
| Celle corrette | 5 | 5 |

## Lettura del risultato

A soglia 9 il pruning elimina 736 regole su 8961 (8.2%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.3571 a 0.3571, l'F1 da 0.5263 a 0.5263. Il tempo passa da 33.54 s a 30.84 s (Speedup +8.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
