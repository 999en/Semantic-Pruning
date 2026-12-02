# Benchmark RENUVER — bridges_42_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 3842 | -1539 (28.6%) |
| Precision | 0.7600 | 0.7600 | +0.0000 |
| Recall | 0.4524 | 0.4524 | +0.0000 |
| F1-Score | 0.5672 | 0.5672 | +0.0000 |
| Tempo (s) | 36.51 | 25.52 | -30.1% |
| Speedup | — | +30.1% | — |
| Pruning Ratio | — | 28.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 25 | 25 |
| Celle corrette | 19 | 19 |

## Lettura del risultato

A soglia 6 il pruning elimina 1539 regole su 5381 (28.6%). La Precision passa da 0.7600 a 0.7600, la Recall da 0.4524 a 0.4524, l'F1 da 0.5672 a 0.5672. Il tempo passa da 36.51 s a 25.52 s (Speedup +30.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
