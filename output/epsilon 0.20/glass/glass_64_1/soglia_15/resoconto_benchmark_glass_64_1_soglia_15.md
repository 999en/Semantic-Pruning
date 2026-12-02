# Benchmark RENUVER — glass_64_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_15_glass.csv`
- RFD potate: `rfd_potate_glass_64_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 27445 | 11477 | -15968 (58.2%) |
| Precision | 0.5294 | 0.5294 | +0.0000 |
| Recall | 0.1406 | 0.1406 | +0.0000 |
| F1-Score | 0.2222 | 0.2222 | +0.0000 |
| Tempo (s) | 21.40 | 14.26 | -33.4% |
| Speedup | — | +33.4% | — |
| Pruning Ratio | — | 58.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 17 | 17 |
| Celle corrette | 9 | 9 |

## Lettura del risultato

A soglia 15 il pruning elimina 15968 regole su 27445 (58.2%). La Precision passa da 0.5294 a 0.5294, la Recall da 0.1406 a 0.1406, l'F1 da 0.2222 a 0.2222. Il tempo passa da 21.40 s a 14.26 s (Speedup +33.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
