# Benchmark RENUVER — restaurant_518_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 865 | -397 (31.5%) |
| Precision | 0.7248 | 0.7047 | -0.0201 |
| Recall | 0.2085 | 0.2027 | -0.0058 |
| F1-Score | 0.3238 | 0.3148 | -0.0090 |
| Tempo (s) | 1031.85 | 746.85 | -27.6% |
| Speedup | — | +27.6% | — |
| Pruning Ratio | — | 31.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 149 | 149 |
| Celle corrette | 108 | 105 |

## Lettura del risultato

A soglia 12 il pruning elimina 397 regole su 1262 (31.5%). La Precision passa da 0.7248 a 0.7047, la Recall da 0.2085 a 0.2027, l'F1 da 0.3238 a 0.3148. Il tempo passa da 1031.85 s a 746.85 s (Speedup +27.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
