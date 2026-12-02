# Benchmark RENUVER — restaurant_2074_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 724 | -538 (42.6%) |
| Precision | 0.5950 | 0.5869 | -0.0081 |
| Recall | 0.1268 | 0.1254 | -0.0014 |
| F1-Score | 0.2091 | 0.2066 | -0.0025 |
| Tempo (s) | 1009.98 | 588.16 | -41.8% |
| Speedup | — | +41.8% | — |
| Pruning Ratio | — | 42.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 442 | 443 |
| Celle corrette | 263 | 260 |

## Lettura del risultato

A soglia 12 il pruning elimina 538 regole su 1262 (42.6%). La Precision passa da 0.5950 a 0.5869, la Recall da 0.1268 a 0.1254, l'F1 da 0.2091 a 0.2066. Il tempo passa da 1009.98 s a 588.16 s (Speedup +41.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
