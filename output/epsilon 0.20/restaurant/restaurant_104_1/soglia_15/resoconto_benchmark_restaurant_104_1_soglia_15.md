# Benchmark RENUVER — restaurant_104_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1359 | -602 (30.7%) |
| Precision | 0.3404 | 0.3556 | +0.0151 |
| Recall | 0.1538 | 0.1538 | +0.0000 |
| F1-Score | 0.2119 | 0.2148 | +0.0028 |
| Tempo (s) | 658.78 | 409.67 | -37.8% |
| Speedup | — | +37.8% | — |
| Pruning Ratio | — | 30.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 47 | 45 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 15 il pruning elimina 602 regole su 1961 (30.7%). La Precision passa da 0.3404 a 0.3556, la Recall da 0.1538 a 0.1538, l'F1 da 0.2119 a 0.2148. Il tempo passa da 658.78 s a 409.67 s (Speedup +37.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
