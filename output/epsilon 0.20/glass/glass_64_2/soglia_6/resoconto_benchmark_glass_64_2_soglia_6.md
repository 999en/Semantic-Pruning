# Benchmark RENUVER — glass_64_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_64_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 4424 | -1339 (23.2%) |
| Precision | 0.7619 | 0.7619 | +0.0000 |
| Recall | 0.2500 | 0.2500 | +0.0000 |
| F1-Score | 0.3765 | 0.3765 | +0.0000 |
| Tempo (s) | 7.59 | 6.27 | -17.4% |
| Speedup | — | +17.4% | — |
| Pruning Ratio | — | 23.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 21 | 21 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 6 il pruning elimina 1339 regole su 5763 (23.2%). La Precision passa da 0.7619 a 0.7619, la Recall da 0.2500 a 0.2500, l'F1 da 0.3765 a 0.3765. Il tempo passa da 7.59 s a 6.27 s (Speedup +17.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
