# Benchmark RENUVER — glass_22_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_22_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_22_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_22_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 11351 | -7396 (39.5%) |
| Precision | 0.8889 | 0.8889 | +0.0000 |
| Recall | 0.3636 | 0.3636 | +0.0000 |
| F1-Score | 0.5161 | 0.5161 | +0.0000 |
| Tempo (s) | 13.53 | 9.64 | -28.8% |
| Speedup | — | +28.8% | — |
| Pruning Ratio | — | 39.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 22 | 22 |
| Celle imputate | 9 | 9 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 12 il pruning elimina 7396 regole su 18747 (39.5%). La Precision passa da 0.8889 a 0.8889, la Recall da 0.3636 a 0.3636, l'F1 da 0.5161 a 0.5161. Il tempo passa da 13.53 s a 9.64 s (Speedup +28.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
