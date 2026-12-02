# Benchmark RENUVER — glass_86_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_86_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 3581 | -2182 (37.9%) |
| Precision | 0.6400 | 0.6400 | +0.0000 |
| Recall | 0.1860 | 0.1860 | +0.0000 |
| F1-Score | 0.2883 | 0.2883 | +0.0000 |
| Tempo (s) | 8.55 | 5.27 | -38.4% |
| Speedup | — | +38.4% | — |
| Pruning Ratio | — | 37.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 25 | 25 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 6 il pruning elimina 2182 regole su 5763 (37.9%). La Precision passa da 0.6400 a 0.6400, la Recall da 0.1860 a 0.1860, l'F1 da 0.2883 a 0.2883. Il tempo passa da 8.55 s a 5.27 s (Speedup +38.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
