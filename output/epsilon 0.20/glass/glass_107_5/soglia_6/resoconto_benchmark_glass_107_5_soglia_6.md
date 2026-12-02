# Benchmark RENUVER — glass_107_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_107_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_107_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_107_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 3932 | -1831 (31.8%) |
| Precision | 0.6486 | 0.6216 | -0.0270 |
| Recall | 0.2243 | 0.2150 | -0.0093 |
| F1-Score | 0.3333 | 0.3194 | -0.0139 |
| Tempo (s) | 8.89 | 7.30 | -18.0% |
| Speedup | — | +18.0% | — |
| Pruning Ratio | — | 31.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 107 | 107 |
| Celle imputate | 37 | 37 |
| Celle corrette | 24 | 23 |

## Lettura del risultato

A soglia 6 il pruning elimina 1831 regole su 5763 (31.8%). La Precision passa da 0.6486 a 0.6216, la Recall da 0.2243 a 0.2150, l'F1 da 0.3333 a 0.3194. Il tempo passa da 8.89 s a 7.30 s (Speedup +18.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
