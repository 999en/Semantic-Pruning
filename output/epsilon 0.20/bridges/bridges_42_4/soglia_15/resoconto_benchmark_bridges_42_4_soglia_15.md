# Benchmark RENUVER — bridges_42_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 13046 | -5798 (30.8%) |
| Precision | 0.8065 | 0.8333 | +0.0269 |
| Recall | 0.5952 | 0.5952 | +0.0000 |
| F1-Score | 0.6849 | 0.6944 | +0.0095 |
| Tempo (s) | 144.03 | 95.46 | -33.7% |
| Speedup | — | +33.7% | — |
| Pruning Ratio | — | 30.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 31 | 30 |
| Celle corrette | 25 | 25 |

## Lettura del risultato

A soglia 15 il pruning elimina 5798 regole su 18844 (30.8%). La Precision passa da 0.8065 a 0.8333, la Recall da 0.5952 a 0.5952, l'F1 da 0.6849 a 0.6944. Il tempo passa da 144.03 s a 95.46 s (Speedup +33.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
