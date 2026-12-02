# Benchmark RENUVER — bridges_28_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4830 | -551 (10.2%) |
| Precision | 0.9375 | 0.9375 | +0.0000 |
| Recall | 0.5357 | 0.5357 | +0.0000 |
| F1-Score | 0.6818 | 0.6818 | +0.0000 |
| Tempo (s) | 28.51 | 25.55 | -10.4% |
| Speedup | — | +10.4% | — |
| Pruning Ratio | — | 10.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 16 | 16 |
| Celle corrette | 15 | 15 |

## Lettura del risultato

A soglia 6 il pruning elimina 551 regole su 5381 (10.2%). La Precision passa da 0.9375 a 0.9375, la Recall da 0.5357 a 0.5357, l'F1 da 0.6818 a 0.6818. Il tempo passa da 28.51 s a 25.55 s (Speedup +10.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
