# Benchmark RENUVER — bridges_70_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1597 | -233 (12.7%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.3714 | 0.3571 | -0.0143 |
| F1-Score | 0.5417 | 0.5263 | -0.0154 |
| Tempo (s) | 11.04 | 10.11 | -8.4% |
| Speedup | — | +8.4% | — |
| Pruning Ratio | — | 12.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 26 | 25 |
| Celle corrette | 26 | 25 |

## Lettura del risultato

A soglia 3 il pruning elimina 233 regole su 1830 (12.7%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.3714 a 0.3571, l'F1 da 0.5417 a 0.5263. Il tempo passa da 11.04 s a 10.11 s (Speedup +8.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
