# Benchmark RENUVER — glass_64_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_64_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 3919 | -1844 (32.0%) |
| Precision | 0.5789 | 0.5789 | +0.0000 |
| Recall | 0.1719 | 0.1719 | +0.0000 |
| F1-Score | 0.2651 | 0.2651 | +0.0000 |
| Tempo (s) | 8.12 | 6.55 | -19.3% |
| Speedup | — | +19.3% | — |
| Pruning Ratio | — | 32.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 19 | 19 |
| Celle corrette | 11 | 11 |

## Lettura del risultato

A soglia 6 il pruning elimina 1844 regole su 5763 (32.0%). La Precision passa da 0.5789 a 0.5789, la Recall da 0.1719 a 0.1719, l'F1 da 0.2651 a 0.2651. Il tempo passa da 8.12 s a 6.55 s (Speedup +19.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
