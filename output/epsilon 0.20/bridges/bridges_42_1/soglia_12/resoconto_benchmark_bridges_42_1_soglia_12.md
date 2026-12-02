# Benchmark RENUVER — bridges_42_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 10349 | -4362 (29.7%) |
| Precision | 0.8750 | 0.9200 | +0.0450 |
| Recall | 0.5000 | 0.5476 | +0.0476 |
| F1-Score | 0.6364 | 0.6866 | +0.0502 |
| Tempo (s) | 102.60 | 69.80 | -32.0% |
| Speedup | — | +32.0% | — |
| Pruning Ratio | — | 29.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 24 | 25 |
| Celle corrette | 21 | 23 |

## Lettura del risultato

A soglia 12 il pruning elimina 4362 regole su 14711 (29.7%). La Precision passa da 0.8750 a 0.9200, la Recall da 0.5000 a 0.5476, l'F1 da 0.6364 a 0.6866. Il tempo passa da 102.60 s a 69.80 s (Speedup +32.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
