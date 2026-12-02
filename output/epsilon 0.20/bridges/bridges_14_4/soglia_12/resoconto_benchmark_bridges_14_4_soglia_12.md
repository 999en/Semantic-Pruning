# Benchmark RENUVER — bridges_14_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_14_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_14_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_14_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 12496 | -2215 (15.1%) |
| Precision | 0.8000 | 0.8000 | +0.0000 |
| Recall | 0.5714 | 0.5714 | +0.0000 |
| F1-Score | 0.6667 | 0.6667 | +0.0000 |
| Tempo (s) | 87.59 | 80.12 | -8.5% |
| Speedup | — | +8.5% | — |
| Pruning Ratio | — | 15.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 14 | 14 |
| Celle imputate | 10 | 10 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 12 il pruning elimina 2215 regole su 14711 (15.1%). La Precision passa da 0.8000 a 0.8000, la Recall da 0.5714 a 0.5714, l'F1 da 0.6667 a 0.6667. Il tempo passa da 87.59 s a 80.12 s (Speedup +8.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
