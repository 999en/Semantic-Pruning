# Benchmark RENUVER — bridges_28_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 13075 | -1636 (11.1%) |
| Precision | 0.9412 | 0.9412 | +0.0000 |
| Recall | 0.5714 | 0.5714 | +0.0000 |
| F1-Score | 0.7111 | 0.7111 | +0.0000 |
| Tempo (s) | 79.79 | 70.92 | -11.1% |
| Speedup | — | +11.1% | — |
| Pruning Ratio | — | 11.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 17 | 17 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 12 il pruning elimina 1636 regole su 14711 (11.1%). La Precision passa da 0.9412 a 0.9412, la Recall da 0.5714 a 0.5714, l'F1 da 0.7111 a 0.7111. Il tempo passa da 79.79 s a 70.92 s (Speedup +11.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
