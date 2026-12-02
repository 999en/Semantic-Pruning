# Benchmark RENUVER — glass_64_3, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_3.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_64_3_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1219 | -292 (19.3%) |
| Precision | 0.4737 | 0.4737 | +0.0000 |
| Recall | 0.1406 | 0.1406 | +0.0000 |
| F1-Score | 0.2169 | 0.2169 | +0.0000 |
| Tempo (s) | 3.83 | 3.43 | -10.4% |
| Speedup | — | +10.4% | — |
| Pruning Ratio | — | 19.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 19 | 19 |
| Celle corrette | 9 | 9 |

## Lettura del risultato

A soglia 3 il pruning elimina 292 regole su 1511 (19.3%). La Precision passa da 0.4737 a 0.4737, la Recall da 0.1406 a 0.1406, l'F1 da 0.2169 a 0.2169. Il tempo passa da 3.83 s a 3.43 s (Speedup +10.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
