# Benchmark RENUVER — glass_107_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_107_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_107_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_9_glass.csv`
- RFD potate: `rfd_potate_glass_107_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 11648 | 6954 | -4694 (40.3%) |
| Precision | 0.6486 | 0.6486 | +0.0000 |
| Recall | 0.2243 | 0.2243 | +0.0000 |
| F1-Score | 0.3333 | 0.3333 | +0.0000 |
| Tempo (s) | 14.71 | 10.13 | -31.2% |
| Speedup | — | +31.2% | — |
| Pruning Ratio | — | 40.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 107 | 107 |
| Celle imputate | 37 | 37 |
| Celle corrette | 24 | 24 |

## Lettura del risultato

A soglia 9 il pruning elimina 4694 regole su 11648 (40.3%). La Precision passa da 0.6486 a 0.6486, la Recall da 0.2243 a 0.2243, l'F1 da 0.3333 a 0.3333. Il tempo passa da 14.71 s a 10.13 s (Speedup +31.2%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
