# Benchmark RENUVER — glass_43_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_43_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_43_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_43_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 10430 | -8317 (44.4%) |
| Precision | 0.6429 | 0.6429 | +0.0000 |
| Recall | 0.2093 | 0.2093 | +0.0000 |
| F1-Score | 0.3158 | 0.3158 | +0.0000 |
| Tempo (s) | 14.90 | 10.78 | -27.7% |
| Speedup | — | +27.7% | — |
| Pruning Ratio | — | 44.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 43 | 43 |
| Celle imputate | 14 | 14 |
| Celle corrette | 9 | 9 |

## Lettura del risultato

A soglia 12 il pruning elimina 8317 regole su 18747 (44.4%). La Precision passa da 0.6429 a 0.6429, la Recall da 0.2093 a 0.2093, l'F1 da 0.3158 a 0.3158. Il tempo passa da 14.90 s a 10.78 s (Speedup +27.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
