# Benchmark RENUVER — glass_86_2, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_2.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_9_glass.csv`
- RFD potate: `rfd_potate_glass_86_2_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 11648 | 6396 | -5252 (45.1%) |
| Precision | 0.5652 | 0.5652 | +0.0000 |
| Recall | 0.1512 | 0.1512 | +0.0000 |
| F1-Score | 0.2385 | 0.2385 | +0.0000 |
| Tempo (s) | 13.97 | 8.74 | -37.4% |
| Speedup | — | +37.4% | — |
| Pruning Ratio | — | 45.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 23 | 23 |
| Celle corrette | 13 | 13 |

## Lettura del risultato

A soglia 9 il pruning elimina 5252 regole su 11648 (45.1%). La Precision passa da 0.5652 a 0.5652, la Recall da 0.1512 a 0.1512, l'F1 da 0.2385 a 0.2385. Il tempo passa da 13.97 s a 8.74 s (Speedup +37.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
