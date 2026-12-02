# Benchmark RENUVER — restaurant_155_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 97 | -27 (21.8%) |
| Precision | 0.8148 | 0.8077 | -0.0071 |
| Recall | 0.1419 | 0.1355 | -0.0065 |
| F1-Score | 0.2418 | 0.2320 | -0.0097 |
| Tempo (s) | 72.19 | 49.88 | -30.9% |
| Speedup | — | +30.9% | — |
| Pruning Ratio | — | 21.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 27 | 26 |
| Celle corrette | 22 | 21 |

## Lettura del risultato

A soglia 6 il pruning elimina 27 regole su 124 (21.8%). La Precision passa da 0.8148 a 0.8077, la Recall da 0.1419 a 0.1355, l'F1 da 0.2418 a 0.2320. Il tempo passa da 72.19 s a 49.88 s (Speedup +30.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
