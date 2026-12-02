# Benchmark RENUVER — restaurant_52_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1128 | -833 (42.5%) |
| Precision | 0.2083 | 0.2174 | +0.0091 |
| Recall | 0.0962 | 0.0962 | +0.0000 |
| F1-Score | 0.1316 | 0.1333 | +0.0018 |
| Tempo (s) | 348.18 | 151.85 | -56.4% |
| Speedup | — | +56.4% | — |
| Pruning Ratio | — | 42.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 24 | 23 |
| Celle corrette | 5 | 5 |

## Lettura del risultato

A soglia 15 il pruning elimina 833 regole su 1961 (42.5%). La Precision passa da 0.2083 a 0.2174, la Recall da 0.0962 a 0.0962, l'F1 da 0.1316 a 0.1333. Il tempo passa da 348.18 s a 151.85 s (Speedup +56.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
