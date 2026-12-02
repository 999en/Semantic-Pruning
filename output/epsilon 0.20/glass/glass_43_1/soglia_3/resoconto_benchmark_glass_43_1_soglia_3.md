# Benchmark RENUVER — glass_43_1, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_43_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_43_1.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_43_1_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1290 | -221 (14.6%) |
| Precision | 0.8125 | 0.8125 | +0.0000 |
| Recall | 0.3023 | 0.3023 | +0.0000 |
| F1-Score | 0.4407 | 0.4407 | +0.0000 |
| Tempo (s) | 3.31 | 2.97 | -10.4% |
| Speedup | — | +10.4% | — |
| Pruning Ratio | — | 14.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 43 | 43 |
| Celle imputate | 16 | 16 |
| Celle corrette | 13 | 13 |

## Lettura del risultato

A soglia 3 il pruning elimina 221 regole su 1511 (14.6%). La Precision passa da 0.8125 a 0.8125, la Recall da 0.3023 a 0.3023, l'F1 da 0.4407 a 0.4407. Il tempo passa da 3.31 s a 2.97 s (Speedup +10.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
