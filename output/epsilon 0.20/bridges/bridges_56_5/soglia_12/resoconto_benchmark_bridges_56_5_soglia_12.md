# Benchmark RENUVER — bridges_56_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 10238 | -4473 (30.4%) |
| Precision | 0.8537 | 0.8293 | -0.0244 |
| Recall | 0.6250 | 0.6071 | -0.0179 |
| F1-Score | 0.7216 | 0.7010 | -0.0206 |
| Tempo (s) | 146.31 | 108.00 | -26.2% |
| Speedup | — | +26.2% | — |
| Pruning Ratio | — | 30.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 41 | 41 |
| Celle corrette | 35 | 34 |

## Lettura del risultato

A soglia 12 il pruning elimina 4473 regole su 14711 (30.4%). La Precision passa da 0.8537 a 0.8293, la Recall da 0.6250 a 0.6071, l'F1 da 0.7216 a 0.7010. Il tempo passa da 146.31 s a 108.00 s (Speedup +26.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
