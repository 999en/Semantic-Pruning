# Benchmark RENUVER — bridges_42_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 10329 | -4382 (29.8%) |
| Precision | 0.8000 | 0.8333 | +0.0333 |
| Recall | 0.5714 | 0.5952 | +0.0238 |
| F1-Score | 0.6667 | 0.6944 | +0.0278 |
| Tempo (s) | 99.30 | 65.48 | -34.1% |
| Speedup | — | +34.1% | — |
| Pruning Ratio | — | 29.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 30 | 30 |
| Celle corrette | 24 | 25 |

## Lettura del risultato

A soglia 12 il pruning elimina 4382 regole su 14711 (29.8%). La Precision passa da 0.8000 a 0.8333, la Recall da 0.5714 a 0.5952, l'F1 da 0.6667 a 0.6944. Il tempo passa da 99.30 s a 65.48 s (Speedup +34.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
