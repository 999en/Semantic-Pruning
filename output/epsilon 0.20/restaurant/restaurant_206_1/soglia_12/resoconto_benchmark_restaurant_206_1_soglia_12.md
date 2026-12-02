# Benchmark RENUVER — restaurant_206_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 804 | -458 (36.3%) |
| Precision | 0.8182 | 0.8182 | +0.0000 |
| Recall | 0.2184 | 0.2184 | +0.0000 |
| F1-Score | 0.3448 | 0.3448 | +0.0000 |
| Tempo (s) | 669.95 | 415.35 | -38.0% |
| Speedup | — | +38.0% | — |
| Pruning Ratio | — | 36.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 55 | 55 |
| Celle corrette | 45 | 45 |

## Lettura del risultato

A soglia 12 il pruning elimina 458 regole su 1262 (36.3%). La Precision passa da 0.8182 a 0.8182, la Recall da 0.2184 a 0.2184, l'F1 da 0.3448 a 0.3448. Il tempo passa da 669.95 s a 415.35 s (Speedup +38.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
