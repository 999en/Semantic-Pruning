# Benchmark RENUVER — bridges_42_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 9422 | -5289 (36.0%) |
| Precision | 0.8966 | 0.8966 | +0.0000 |
| Recall | 0.6190 | 0.6190 | +0.0000 |
| F1-Score | 0.7324 | 0.7324 | +0.0000 |
| Tempo (s) | 122.03 | 83.51 | -31.6% |
| Speedup | — | +31.6% | — |
| Pruning Ratio | — | 36.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 29 | 29 |
| Celle corrette | 26 | 26 |

## Lettura del risultato

A soglia 12 il pruning elimina 5289 regole su 14711 (36.0%). La Precision passa da 0.8966 a 0.8966, la Recall da 0.6190 a 0.6190, l'F1 da 0.7324 a 0.7324. Il tempo passa da 122.03 s a 83.51 s (Speedup +31.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
