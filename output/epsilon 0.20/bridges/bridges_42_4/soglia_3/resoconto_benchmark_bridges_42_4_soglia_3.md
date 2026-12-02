# Benchmark RENUVER — bridges_42_4, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_4.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_4_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1548 | -282 (15.4%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.4048 | 0.4048 | +0.0000 |
| F1-Score | 0.5763 | 0.5763 | +0.0000 |
| Tempo (s) | 9.00 | 7.29 | -18.9% |
| Speedup | — | +18.9% | — |
| Pruning Ratio | — | 15.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 17 | 17 |
| Celle corrette | 17 | 17 |

## Lettura del risultato

A soglia 3 il pruning elimina 282 regole su 1830 (15.4%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.4048 a 0.4048, l'F1 da 0.5763 a 0.5763. Il tempo passa da 9.00 s a 7.29 s (Speedup +18.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
