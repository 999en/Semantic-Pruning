# Benchmark RENUVER — restaurant_155_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1378 | -583 (29.7%) |
| Precision | 0.2364 | 0.2364 | +0.0000 |
| Recall | 0.0839 | 0.0839 | +0.0000 |
| F1-Score | 0.1238 | 0.1238 | +0.0000 |
| Tempo (s) | 944.18 | 538.30 | -43.0% |
| Speedup | — | +43.0% | — |
| Pruning Ratio | — | 29.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 55 | 55 |
| Celle corrette | 13 | 13 |

## Lettura del risultato

A soglia 15 il pruning elimina 583 regole su 1961 (29.7%). La Precision passa da 0.2364 a 0.2364, la Recall da 0.0839 a 0.0839, l'F1 da 0.1238 a 0.1238. Il tempo passa da 944.18 s a 538.30 s (Speedup +43.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
