# Benchmark RENUVER — glass_64_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_6_glass.csv`
- RFD potate: `rfd_potate_glass_64_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5763 | 3409 | -2354 (40.8%) |
| Precision | 0.4706 | 0.4706 | +0.0000 |
| Recall | 0.1250 | 0.1250 | +0.0000 |
| F1-Score | 0.1975 | 0.1975 | +0.0000 |
| Tempo (s) | 8.41 | 6.20 | -26.3% |
| Speedup | — | +26.3% | — |
| Pruning Ratio | — | 40.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 17 | 17 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 6 il pruning elimina 2354 regole su 5763 (40.8%). La Precision passa da 0.4706 a 0.4706, la Recall da 0.1250 a 0.1250, l'F1 da 0.1975 a 0.1975. Il tempo passa da 8.41 s a 6.20 s (Speedup +26.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
