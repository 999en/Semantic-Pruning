# Benchmark RENUVER — bridges_56_4, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_4.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_4_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1521 | -309 (16.9%) |
| Precision | 0.9615 | 0.9615 | +0.0000 |
| Recall | 0.4464 | 0.4464 | +0.0000 |
| F1-Score | 0.6098 | 0.6098 | +0.0000 |
| Tempo (s) | 10.43 | 8.48 | -18.7% |
| Speedup | — | +18.7% | — |
| Pruning Ratio | — | 16.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 26 | 26 |
| Celle corrette | 25 | 25 |

## Lettura del risultato

A soglia 3 il pruning elimina 309 regole su 1830 (16.9%). La Precision passa da 0.9615 a 0.9615, la Recall da 0.4464 a 0.4464, l'F1 da 0.6098 a 0.6098. Il tempo passa da 10.43 s a 8.48 s (Speedup +18.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
