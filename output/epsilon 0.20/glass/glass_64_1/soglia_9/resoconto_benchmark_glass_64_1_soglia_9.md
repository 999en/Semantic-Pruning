# Benchmark RENUVER — glass_64_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_9_glass.csv`
- RFD potate: `rfd_potate_glass_64_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 11648 | 5949 | -5699 (48.9%) |
| Precision | 0.5294 | 0.5294 | +0.0000 |
| Recall | 0.1406 | 0.1406 | +0.0000 |
| F1-Score | 0.2222 | 0.2222 | +0.0000 |
| Tempo (s) | 12.56 | 8.67 | -31.0% |
| Speedup | — | +31.0% | — |
| Pruning Ratio | — | 48.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 17 | 17 |
| Celle corrette | 9 | 9 |

## Lettura del risultato

A soglia 9 il pruning elimina 5699 regole su 11648 (48.9%). La Precision passa da 0.5294 a 0.5294, la Recall da 0.1406 a 0.1406, l'F1 da 0.2222 a 0.2222. Il tempo passa da 12.56 s a 8.67 s (Speedup +31.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
