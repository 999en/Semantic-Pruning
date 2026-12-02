# Benchmark RENUVER — restaurant_1037_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 844 | -418 (33.1%) |
| Precision | 0.7048 | 0.6996 | -0.0052 |
| Recall | 0.1842 | 0.1842 | +0.0000 |
| F1-Score | 0.2920 | 0.2916 | -0.0004 |
| Tempo (s) | 1160.85 | 795.12 | -31.5% |
| Speedup | — | +31.5% | — |
| Pruning Ratio | — | 33.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 271 | 273 |
| Celle corrette | 191 | 191 |

## Lettura del risultato

A soglia 12 il pruning elimina 418 regole su 1262 (33.1%). La Precision passa da 0.7048 a 0.6996, la Recall da 0.1842 a 0.1842, l'F1 da 0.2920 a 0.2916. Il tempo passa da 1160.85 s a 795.12 s (Speedup +31.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
