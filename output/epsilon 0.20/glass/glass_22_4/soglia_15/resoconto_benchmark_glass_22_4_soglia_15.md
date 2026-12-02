# Benchmark RENUVER — glass_22_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_22_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_22_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_15_glass.csv`
- RFD potate: `rfd_potate_glass_22_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 27445 | 14326 | -13119 (47.8%) |
| Precision | 0.4286 | 0.4286 | +0.0000 |
| Recall | 0.1364 | 0.1364 | +0.0000 |
| F1-Score | 0.2069 | 0.2069 | +0.0000 |
| Tempo (s) | 16.97 | 16.19 | -4.6% |
| Speedup | — | +4.6% | — |
| Pruning Ratio | — | 47.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 22 | 22 |
| Celle imputate | 7 | 7 |
| Celle corrette | 3 | 3 |

## Lettura del risultato

A soglia 15 il pruning elimina 13119 regole su 27445 (47.8%). La Precision passa da 0.4286 a 0.4286, la Recall da 0.1364 a 0.1364, l'F1 da 0.2069 a 0.2069. Il tempo passa da 16.97 s a 16.19 s (Speedup +4.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
