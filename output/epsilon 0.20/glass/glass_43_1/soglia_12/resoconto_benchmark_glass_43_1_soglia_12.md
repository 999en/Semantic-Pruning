# Benchmark RENUVER — glass_43_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_43_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_43_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_43_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 10254 | -8493 (45.3%) |
| Precision | 0.8235 | 0.8235 | +0.0000 |
| Recall | 0.3256 | 0.3256 | +0.0000 |
| F1-Score | 0.4667 | 0.4667 | +0.0000 |
| Tempo (s) | 14.20 | 11.06 | -22.1% |
| Speedup | — | +22.1% | — |
| Pruning Ratio | — | 45.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 43 | 43 |
| Celle imputate | 17 | 17 |
| Celle corrette | 14 | 14 |

## Lettura del risultato

A soglia 12 il pruning elimina 8493 regole su 18747 (45.3%). La Precision passa da 0.8235 a 0.8235, la Recall da 0.3256 a 0.3256, l'F1 da 0.4667 a 0.4667. Il tempo passa da 14.20 s a 11.06 s (Speedup +22.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
