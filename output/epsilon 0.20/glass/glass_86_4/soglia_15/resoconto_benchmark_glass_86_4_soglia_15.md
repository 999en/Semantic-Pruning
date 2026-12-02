# Benchmark RENUVER — glass_86_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_15_glass.csv`
- RFD potate: `rfd_potate_glass_86_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 27445 | 12476 | -14969 (54.5%) |
| Precision | 0.6400 | 0.6400 | +0.0000 |
| Recall | 0.1860 | 0.1860 | +0.0000 |
| F1-Score | 0.2883 | 0.2883 | +0.0000 |
| Tempo (s) | 21.84 | 10.96 | -49.8% |
| Speedup | — | +49.8% | — |
| Pruning Ratio | — | 54.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 25 | 25 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 15 il pruning elimina 14969 regole su 27445 (54.5%). La Precision passa da 0.6400 a 0.6400, la Recall da 0.1860 a 0.1860, l'F1 da 0.2883 a 0.2883. Il tempo passa da 21.84 s a 10.96 s (Speedup +49.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
