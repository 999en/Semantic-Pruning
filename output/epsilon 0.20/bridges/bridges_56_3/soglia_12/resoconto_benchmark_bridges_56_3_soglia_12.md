# Benchmark RENUVER — bridges_56_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 11094 | -3617 (24.6%) |
| Precision | 0.8857 | 0.8857 | +0.0000 |
| Recall | 0.5536 | 0.5536 | +0.0000 |
| F1-Score | 0.6813 | 0.6813 | +0.0000 |
| Tempo (s) | 132.91 | 115.88 | -12.8% |
| Speedup | — | +12.8% | — |
| Pruning Ratio | — | 24.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 35 | 35 |
| Celle corrette | 31 | 31 |

## Lettura del risultato

A soglia 12 il pruning elimina 3617 regole su 14711 (24.6%). La Precision passa da 0.8857 a 0.8857, la Recall da 0.5536 a 0.5536, l'F1 da 0.6813 a 0.6813. Il tempo passa da 132.91 s a 115.88 s (Speedup +12.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
