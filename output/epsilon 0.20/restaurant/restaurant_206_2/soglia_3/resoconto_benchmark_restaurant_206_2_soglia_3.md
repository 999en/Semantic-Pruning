# Benchmark RENUVER — restaurant_206_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 21 | -4 (16.0%) |
| Precision | 0.8947 | 0.8947 | +0.0000 |
| Recall | 0.0825 | 0.0825 | +0.0000 |
| F1-Score | 0.1511 | 0.1511 | +0.0000 |
| Tempo (s) | 11.15 | 9.70 | -13.1% |
| Speedup | — | +13.1% | — |
| Pruning Ratio | — | 16.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 19 | 19 |
| Celle corrette | 17 | 17 |

## Lettura del risultato

A soglia 3 il pruning elimina 4 regole su 25 (16.0%). La Precision passa da 0.8947 a 0.8947, la Recall da 0.0825 a 0.0825, l'F1 da 0.1511 a 0.1511. Il tempo passa da 11.15 s a 9.70 s (Speedup +13.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
