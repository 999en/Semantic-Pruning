# Benchmark RENUVER — bridges_14_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_14_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_14_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_14_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 13309 | -1402 (9.5%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.5714 | 0.5714 | +0.0000 |
| F1-Score | 0.7273 | 0.7273 | +0.0000 |
| Tempo (s) | 73.04 | 68.00 | -6.9% |
| Speedup | — | +6.9% | — |
| Pruning Ratio | — | 9.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 14 | 14 |
| Celle imputate | 8 | 8 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 12 il pruning elimina 1402 regole su 14711 (9.5%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.5714 a 0.5714, l'F1 da 0.7273 a 0.7273. Il tempo passa da 73.04 s a 68.00 s (Speedup +6.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
