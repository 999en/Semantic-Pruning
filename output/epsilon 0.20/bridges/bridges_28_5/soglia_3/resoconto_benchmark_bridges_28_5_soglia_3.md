# Benchmark RENUVER — bridges_28_5, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_5.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_5_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1660 | -170 (9.3%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.3929 | 0.3929 | +0.0000 |
| F1-Score | 0.5641 | 0.5641 | +0.0000 |
| Tempo (s) | 8.79 | 7.82 | -11.1% |
| Speedup | — | +11.1% | — |
| Pruning Ratio | — | 9.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 11 | 11 |
| Celle corrette | 11 | 11 |

## Lettura del risultato

A soglia 3 il pruning elimina 170 regole su 1830 (9.3%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.3929 a 0.3929, l'F1 da 0.5641 a 0.5641. Il tempo passa da 8.79 s a 7.82 s (Speedup +11.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
