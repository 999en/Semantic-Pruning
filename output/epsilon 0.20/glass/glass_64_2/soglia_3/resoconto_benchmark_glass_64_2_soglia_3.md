# Benchmark RENUVER — glass_64_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_64_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1306 | -205 (13.6%) |
| Precision | 0.8000 | 0.8000 | +0.0000 |
| Recall | 0.2500 | 0.2500 | +0.0000 |
| F1-Score | 0.3810 | 0.3810 | +0.0000 |
| Tempo (s) | 3.73 | 3.05 | -18.3% |
| Speedup | — | +18.3% | — |
| Pruning Ratio | — | 13.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 20 | 20 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 3 il pruning elimina 205 regole su 1511 (13.6%). La Precision passa da 0.8000 a 0.8000, la Recall da 0.2500 a 0.2500, l'F1 da 0.3810 a 0.3810. Il tempo passa da 3.73 s a 3.05 s (Speedup +18.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
