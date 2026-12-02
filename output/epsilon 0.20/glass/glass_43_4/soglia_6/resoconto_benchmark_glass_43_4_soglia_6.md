# Benchmark RENUVER — glass_43_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_43_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_43_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_43_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 3892 | -1871 (32.5%) |
| Precision | 0.6429 | 0.6429 | +0.0000 |
| Recall | 0.2093 | 0.2093 | +0.0000 |
| F1-Score | 0.3158 | 0.3158 | +0.0000 |
| Tempo (s) | 7.54 | 6.14 | -18.6% |
| Speedup | — | +18.6% | — |
| Pruning Ratio | — | 32.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 43 | 43 |
| Celle imputate | 14 | 14 |
| Celle corrette | 9 | 9 |

## Lettura del risultato

A soglia 6 il pruning elimina 1871 regole su 5763 (32.5%). La Precision passa da 0.6429 a 0.6429, la Recall da 0.2093 a 0.2093, l'F1 da 0.3158 a 0.3158. Il tempo passa da 7.54 s a 6.14 s (Speedup +18.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
