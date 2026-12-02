# Benchmark RENUVER — restaurant_104_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 67 | -57 (46.0%) |
| Precision | 0.9231 | 0.9167 | -0.0064 |
| Recall | 0.1154 | 0.1058 | -0.0096 |
| F1-Score | 0.2051 | 0.1897 | -0.0155 |
| Tempo (s) | 46.35 | 12.25 | -73.6% |
| Speedup | — | +73.6% | — |
| Pruning Ratio | — | 46.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 13 | 12 |
| Celle corrette | 12 | 11 |

## Lettura del risultato

A soglia 6 il pruning elimina 57 regole su 124 (46.0%). La Precision passa da 0.9231 a 0.9167, la Recall da 0.1154 a 0.1058, l'F1 da 0.2051 a 0.1897. Il tempo passa da 46.35 s a 12.25 s (Speedup +73.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
