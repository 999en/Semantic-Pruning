# Benchmark RENUVER — glass_107_1, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_107_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_107_1.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_107_1_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1106 | -405 (26.8%) |
| Precision | 0.7879 | 0.7879 | +0.0000 |
| Recall | 0.2430 | 0.2430 | +0.0000 |
| F1-Score | 0.3714 | 0.3714 | +0.0000 |
| Tempo (s) | 3.75 | 2.71 | -27.7% |
| Speedup | — | +27.7% | — |
| Pruning Ratio | — | 26.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 107 | 107 |
| Celle imputate | 33 | 33 |
| Celle corrette | 26 | 26 |

## Lettura del risultato

A soglia 3 il pruning elimina 405 regole su 1511 (26.8%). La Precision passa da 0.7879 a 0.7879, la Recall da 0.2430 a 0.2430, l'F1 da 0.3714 a 0.3714. Il tempo passa da 3.75 s a 2.71 s (Speedup +27.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
