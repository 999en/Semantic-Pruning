# Benchmark RENUVER — bridges_14_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_14_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_14_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_14_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 5101 | -280 (5.2%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.2857 | 0.2857 | +0.0000 |
| F1-Score | 0.4444 | 0.4444 | +0.0000 |
| Tempo (s) | 20.41 | 18.20 | -10.9% |
| Speedup | — | +10.9% | — |
| Pruning Ratio | — | 5.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 14 | 14 |
| Celle imputate | 4 | 4 |
| Celle corrette | 4 | 4 |

## Lettura del risultato

A soglia 6 il pruning elimina 280 regole su 5381 (5.2%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.2857 a 0.2857, l'F1 da 0.4444 a 0.4444. Il tempo passa da 20.41 s a 18.20 s (Speedup +10.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
