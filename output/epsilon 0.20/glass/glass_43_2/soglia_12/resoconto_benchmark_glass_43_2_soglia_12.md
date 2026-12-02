# Benchmark RENUVER — glass_43_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_43_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_43_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_43_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 8796 | -9951 (53.1%) |
| Precision | 0.6000 | 0.6000 | +0.0000 |
| Recall | 0.2093 | 0.2093 | +0.0000 |
| F1-Score | 0.3103 | 0.3103 | +0.0000 |
| Tempo (s) | 14.84 | 11.18 | -24.6% |
| Speedup | — | +24.6% | — |
| Pruning Ratio | — | 53.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 43 | 43 |
| Celle imputate | 15 | 15 |
| Celle corrette | 9 | 9 |

## Lettura del risultato

A soglia 12 il pruning elimina 9951 regole su 18747 (53.1%). La Precision passa da 0.6000 a 0.6000, la Recall da 0.2093 a 0.2093, l'F1 da 0.3103 a 0.3103. Il tempo passa da 14.84 s a 11.18 s (Speedup +24.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
