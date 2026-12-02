# Benchmark RENUVER — restaurant_52_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 709 | -553 (43.8%) |
| Precision | 0.7500 | 0.7500 | +0.0000 |
| Recall | 0.2308 | 0.2308 | +0.0000 |
| F1-Score | 0.3529 | 0.3529 | +0.0000 |
| Tempo (s) | 253.69 | 201.96 | -20.4% |
| Speedup | — | +20.4% | — |
| Pruning Ratio | — | 43.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 16 | 16 |
| Celle corrette | 12 | 12 |

## Lettura del risultato

A soglia 12 il pruning elimina 553 regole su 1262 (43.8%). La Precision passa da 0.7500 a 0.7500, la Recall da 0.2308 a 0.2308, l'F1 da 0.3529 a 0.3529. Il tempo passa da 253.69 s a 201.96 s (Speedup +20.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
