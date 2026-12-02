# Benchmark RENUVER — bridges_70_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 9998 | -4713 (32.0%) |
| Precision | 0.9048 | 0.9268 | +0.0221 |
| Recall | 0.5429 | 0.5429 | +0.0000 |
| F1-Score | 0.6786 | 0.6847 | +0.0061 |
| Tempo (s) | 161.25 | 108.36 | -32.8% |
| Speedup | — | +32.8% | — |
| Pruning Ratio | — | 32.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 42 | 41 |
| Celle corrette | 38 | 38 |

## Lettura del risultato

A soglia 12 il pruning elimina 4713 regole su 14711 (32.0%). La Precision passa da 0.9048 a 0.9268, la Recall da 0.5429 a 0.5429, l'F1 da 0.6786 a 0.6847. Il tempo passa da 161.25 s a 108.36 s (Speedup +32.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
