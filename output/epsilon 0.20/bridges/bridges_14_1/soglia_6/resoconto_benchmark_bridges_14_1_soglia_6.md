# Benchmark RENUVER — bridges_14_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_14_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_14_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_14_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4761 | -620 (11.5%) |
| Precision | 0.9000 | 0.9000 | +0.0000 |
| Recall | 0.6429 | 0.6429 | +0.0000 |
| F1-Score | 0.7500 | 0.7500 | +0.0000 |
| Tempo (s) | 22.12 | 20.77 | -6.1% |
| Speedup | — | +6.1% | — |
| Pruning Ratio | — | 11.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 14 | 14 |
| Celle imputate | 10 | 10 |
| Celle corrette | 9 | 9 |

## Lettura del risultato

A soglia 6 il pruning elimina 620 regole su 5381 (11.5%). La Precision passa da 0.9000 a 0.9000, la Recall da 0.6429 a 0.6429, l'F1 da 0.7500 a 0.7500. Il tempo passa da 22.12 s a 20.77 s (Speedup +6.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
