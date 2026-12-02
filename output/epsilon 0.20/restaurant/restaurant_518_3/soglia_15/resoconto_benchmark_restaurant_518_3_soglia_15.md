# Benchmark RENUVER — restaurant_518_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1322 | -639 (32.6%) |
| Precision | 0.3874 | 0.3854 | -0.0020 |
| Recall | 0.1429 | 0.1429 | +0.0000 |
| F1-Score | 0.2087 | 0.2085 | -0.0003 |
| Tempo (s) | 1587.61 | 1035.72 | -34.8% |
| Speedup | — | +34.8% | — |
| Pruning Ratio | — | 32.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 191 | 192 |
| Celle corrette | 74 | 74 |

## Lettura del risultato

A soglia 15 il pruning elimina 639 regole su 1961 (32.6%). La Precision passa da 0.3874 a 0.3854, la Recall da 0.1429 a 0.1429, l'F1 da 0.2087 a 0.2085. Il tempo passa da 1587.61 s a 1035.72 s (Speedup +34.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
