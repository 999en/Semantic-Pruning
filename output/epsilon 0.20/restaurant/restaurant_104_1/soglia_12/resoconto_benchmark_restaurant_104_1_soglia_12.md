# Benchmark RENUVER — restaurant_104_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 905 | -357 (28.3%) |
| Precision | 0.7647 | 0.7941 | +0.0294 |
| Recall | 0.2500 | 0.2596 | +0.0096 |
| F1-Score | 0.3768 | 0.3913 | +0.0145 |
| Tempo (s) | 363.11 | 227.62 | -37.3% |
| Speedup | — | +37.3% | — |
| Pruning Ratio | — | 28.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 34 | 34 |
| Celle corrette | 26 | 27 |

## Lettura del risultato

A soglia 12 il pruning elimina 357 regole su 1262 (28.3%). La Precision passa da 0.7647 a 0.7941, la Recall da 0.2500 a 0.2596, l'F1 da 0.3768 a 0.3913. Il tempo passa da 363.11 s a 227.62 s (Speedup +37.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
