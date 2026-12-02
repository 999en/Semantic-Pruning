# Benchmark RENUVER — glass_107_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_107_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_107_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_107_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 3079 | -2684 (46.6%) |
| Precision | 0.6429 | 0.6071 | -0.0357 |
| Recall | 0.1682 | 0.1589 | -0.0093 |
| F1-Score | 0.2667 | 0.2519 | -0.0148 |
| Tempo (s) | 9.21 | 6.81 | -26.1% |
| Speedup | — | +26.1% | — |
| Pruning Ratio | — | 46.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 107 | 107 |
| Celle imputate | 28 | 28 |
| Celle corrette | 18 | 17 |

## Lettura del risultato

A soglia 6 il pruning elimina 2684 regole su 5763 (46.6%). La Precision passa da 0.6429 a 0.6071, la Recall da 0.1682 a 0.1589, l'F1 da 0.2667 a 0.2519. Il tempo passa da 9.21 s a 6.81 s (Speedup +26.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
