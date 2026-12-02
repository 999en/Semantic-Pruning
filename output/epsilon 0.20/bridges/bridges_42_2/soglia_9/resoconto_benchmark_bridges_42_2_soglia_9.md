# Benchmark RENUVER — bridges_42_2, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_2.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_2_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 6240 | -2721 (30.4%) |
| Precision | 0.7083 | 0.7500 | +0.0417 |
| Recall | 0.4048 | 0.4286 | +0.0238 |
| F1-Score | 0.5152 | 0.5455 | +0.0303 |
| Tempo (s) | 67.03 | 45.59 | -32.0% |
| Speedup | — | +32.0% | — |
| Pruning Ratio | — | 30.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 24 | 24 |
| Celle corrette | 17 | 18 |

## Lettura del risultato

A soglia 9 il pruning elimina 2721 regole su 8961 (30.4%). La Precision passa da 0.7083 a 0.7500, la Recall da 0.4048 a 0.4286, l'F1 da 0.5152 a 0.5455. Il tempo passa da 67.03 s a 45.59 s (Speedup +32.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
