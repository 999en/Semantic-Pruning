# Benchmark RENUVER — glass_43_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_43_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_43_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_43_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1246 | -265 (17.5%) |
| Precision | 0.5333 | 0.5333 | +0.0000 |
| Recall | 0.1860 | 0.1860 | +0.0000 |
| F1-Score | 0.2759 | 0.2759 | +0.0000 |
| Tempo (s) | 3.50 | 2.94 | -16.0% |
| Speedup | — | +16.0% | — |
| Pruning Ratio | — | 17.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 43 | 43 |
| Celle imputate | 15 | 15 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 3 il pruning elimina 265 regole su 1511 (17.5%). La Precision passa da 0.5333 a 0.5333, la Recall da 0.1860 a 0.1860, l'F1 da 0.2759 a 0.2759. Il tempo passa da 3.50 s a 2.94 s (Speedup +16.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
