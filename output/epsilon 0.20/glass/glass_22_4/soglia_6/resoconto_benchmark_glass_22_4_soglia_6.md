# Benchmark RENUVER — glass_22_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_22_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_22_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_22_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 3878 | -1885 (32.7%) |
| Precision | 0.5000 | 0.5000 | +0.0000 |
| Recall | 0.1364 | 0.1364 | +0.0000 |
| F1-Score | 0.2143 | 0.2143 | +0.0000 |
| Tempo (s) | 7.69 | 6.32 | -17.9% |
| Speedup | — | +17.9% | — |
| Pruning Ratio | — | 32.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 22 | 22 |
| Celle imputate | 6 | 6 |
| Celle corrette | 3 | 3 |

## Lettura del risultato

A soglia 6 il pruning elimina 1885 regole su 5763 (32.7%). La Precision passa da 0.5000 a 0.5000, la Recall da 0.1364 a 0.1364, l'F1 da 0.2143 a 0.2143. Il tempo passa da 7.69 s a 6.32 s (Speedup +17.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
