# Benchmark RENUVER — glass_64_5, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_5.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_64_5_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1373 | -138 (9.1%) |
| Precision | 0.8182 | 0.8182 | +0.0000 |
| Recall | 0.1406 | 0.1406 | +0.0000 |
| F1-Score | 0.2400 | 0.2400 | +0.0000 |
| Tempo (s) | 3.26 | 2.93 | -10.1% |
| Speedup | — | +10.1% | — |
| Pruning Ratio | — | 9.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 11 | 11 |
| Celle corrette | 9 | 9 |

## Lettura del risultato

A soglia 3 il pruning elimina 138 regole su 1511 (9.1%). La Precision passa da 0.8182 a 0.8182, la Recall da 0.1406 a 0.1406, l'F1 da 0.2400 a 0.2400. Il tempo passa da 3.26 s a 2.93 s (Speedup +10.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
