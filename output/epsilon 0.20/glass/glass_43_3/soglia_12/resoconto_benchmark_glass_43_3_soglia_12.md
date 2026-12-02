# Benchmark RENUVER — glass_43_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_43_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_43_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_43_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 11198 | -7549 (40.3%) |
| Precision | 0.7692 | 0.7692 | +0.0000 |
| Recall | 0.2326 | 0.2326 | +0.0000 |
| F1-Score | 0.3571 | 0.3571 | +0.0000 |
| Tempo (s) | 14.31 | 11.88 | -17.0% |
| Speedup | — | +17.0% | — |
| Pruning Ratio | — | 40.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 43 | 43 |
| Celle imputate | 13 | 13 |
| Celle corrette | 10 | 10 |

## Lettura del risultato

A soglia 12 il pruning elimina 7549 regole su 18747 (40.3%). La Precision passa da 0.7692 a 0.7692, la Recall da 0.2326 a 0.2326, l'F1 da 0.3571 a 0.3571. Il tempo passa da 14.31 s a 11.88 s (Speedup +17.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
