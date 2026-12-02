# Benchmark RENUVER — bridges_28_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 16496 | -2348 (12.5%) |
| Precision | 0.9474 | 0.8421 | -0.1053 |
| Recall | 0.6429 | 0.5714 | -0.0714 |
| F1-Score | 0.7660 | 0.6809 | -0.0851 |
| Tempo (s) | 115.95 | 101.44 | -12.5% |
| Speedup | — | +12.5% | — |
| Pruning Ratio | — | 12.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 19 | 19 |
| Celle corrette | 18 | 16 |

## Lettura del risultato

A soglia 15 il pruning elimina 2348 regole su 18844 (12.5%). La Precision passa da 0.9474 a 0.8421, la Recall da 0.6429 a 0.5714, l'F1 da 0.7660 a 0.6809. Il tempo passa da 115.95 s a 101.44 s (Speedup +12.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
