# Benchmark RENUVER — glass_64_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_64_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 11600 | -7147 (38.1%) |
| Precision | 0.7619 | 0.7619 | +0.0000 |
| Recall | 0.2500 | 0.2500 | +0.0000 |
| F1-Score | 0.3765 | 0.3765 | +0.0000 |
| Tempo (s) | 15.29 | 10.37 | -32.2% |
| Speedup | — | +32.2% | — |
| Pruning Ratio | — | 38.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 21 | 21 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 12 il pruning elimina 7147 regole su 18747 (38.1%). La Precision passa da 0.7619 a 0.7619, la Recall da 0.2500 a 0.2500, l'F1 da 0.3765 a 0.3765. Il tempo passa da 15.29 s a 10.37 s (Speedup +32.2%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
