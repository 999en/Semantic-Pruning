# Benchmark RENUVER — bridges_56_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 9612 | -5099 (34.7%) |
| Precision | 0.9730 | 0.9730 | +0.0000 |
| Recall | 0.6429 | 0.6429 | +0.0000 |
| F1-Score | 0.7742 | 0.7742 | +0.0000 |
| Tempo (s) | 136.13 | 98.56 | -27.6% |
| Speedup | — | +27.6% | — |
| Pruning Ratio | — | 34.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 37 | 37 |
| Celle corrette | 36 | 36 |

## Lettura del risultato

A soglia 12 il pruning elimina 5099 regole su 14711 (34.7%). La Precision passa da 0.9730 a 0.9730, la Recall da 0.6429 a 0.6429, l'F1 da 0.7742 a 0.7742. Il tempo passa da 136.13 s a 98.56 s (Speedup +27.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
