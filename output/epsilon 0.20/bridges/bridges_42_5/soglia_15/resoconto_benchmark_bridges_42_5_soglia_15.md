# Benchmark RENUVER — bridges_42_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 15313 | -3531 (18.7%) |
| Precision | 0.9259 | 0.9259 | +0.0000 |
| Recall | 0.5952 | 0.5952 | +0.0000 |
| F1-Score | 0.7246 | 0.7246 | +0.0000 |
| Tempo (s) | 171.26 | 146.53 | -14.4% |
| Speedup | — | +14.4% | — |
| Pruning Ratio | — | 18.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 27 | 27 |
| Celle corrette | 25 | 25 |

## Lettura del risultato

A soglia 15 il pruning elimina 3531 regole su 18844 (18.7%). La Precision passa da 0.9259 a 0.9259, la Recall da 0.5952 a 0.5952, l'F1 da 0.7246 a 0.7246. Il tempo passa da 171.26 s a 146.53 s (Speedup +14.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
