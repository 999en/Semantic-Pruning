# Benchmark RENUVER — glass_64_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_15_glass.csv`
- RFD potate: `rfd_potate_glass_64_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 27445 | 15454 | -11991 (43.7%) |
| Precision | 0.7619 | 0.7619 | +0.0000 |
| Recall | 0.2500 | 0.2500 | +0.0000 |
| F1-Score | 0.3765 | 0.3765 | +0.0000 |
| Tempo (s) | 19.71 | 13.02 | -34.0% |
| Speedup | — | +34.0% | — |
| Pruning Ratio | — | 43.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 21 | 21 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 15 il pruning elimina 11991 regole su 27445 (43.7%). La Precision passa da 0.7619 a 0.7619, la Recall da 0.2500 a 0.2500, l'F1 da 0.3765 a 0.3765. Il tempo passa da 19.71 s a 13.02 s (Speedup +34.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
