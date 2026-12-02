# Benchmark RENUVER — bridges_14_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_14_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_14_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_14_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 17074 | -1770 (9.4%) |
| Precision | 0.8750 | 0.8750 | +0.0000 |
| Recall | 0.5000 | 0.5000 | +0.0000 |
| F1-Score | 0.6364 | 0.6364 | +0.0000 |
| Tempo (s) | 119.87 | 114.40 | -4.6% |
| Speedup | — | +4.6% | — |
| Pruning Ratio | — | 9.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 14 | 14 |
| Celle imputate | 8 | 8 |
| Celle corrette | 7 | 7 |

## Lettura del risultato

A soglia 15 il pruning elimina 1770 regole su 18844 (9.4%). La Precision passa da 0.8750 a 0.8750, la Recall da 0.5000 a 0.5000, l'F1 da 0.6364 a 0.6364. Il tempo passa da 119.87 s a 114.40 s (Speedup +4.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
