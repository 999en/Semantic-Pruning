# Benchmark RENUVER — restaurant_259_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 72 | -52 (41.9%) |
| Precision | 0.6944 | 0.6857 | -0.0087 |
| Recall | 0.0965 | 0.0927 | -0.0039 |
| F1-Score | 0.1695 | 0.1633 | -0.0062 |
| Tempo (s) | 43.81 | 10.32 | -76.5% |
| Speedup | — | +76.5% | — |
| Pruning Ratio | — | 41.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 36 | 35 |
| Celle corrette | 25 | 24 |

## Lettura del risultato

A soglia 6 il pruning elimina 52 regole su 124 (41.9%). La Precision passa da 0.6944 a 0.6857, la Recall da 0.0965 a 0.0927, l'F1 da 0.1695 a 0.1633. Il tempo passa da 43.81 s a 10.32 s (Speedup +76.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
