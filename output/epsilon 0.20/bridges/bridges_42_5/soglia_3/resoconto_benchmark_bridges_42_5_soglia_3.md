# Benchmark RENUVER — bridges_42_5, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_5.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_5_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1585 | -245 (13.4%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.4286 | 0.4286 | +0.0000 |
| F1-Score | 0.6000 | 0.6000 | +0.0000 |
| Tempo (s) | 10.51 | 9.38 | -10.8% |
| Speedup | — | +10.8% | — |
| Pruning Ratio | — | 13.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 18 | 18 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 3 il pruning elimina 245 regole su 1830 (13.4%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.4286 a 0.4286, l'F1 da 0.6000 a 0.6000. Il tempo passa da 10.51 s a 9.38 s (Speedup +10.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
