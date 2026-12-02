# Benchmark RENUVER — restaurant_104_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 13 | -12 (48.0%) |
| Precision | 0.8571 | 0.8571 | +0.0000 |
| Recall | 0.0577 | 0.0577 | +0.0000 |
| F1-Score | 0.1081 | 0.1081 | +0.0000 |
| Tempo (s) | 10.28 | 8.45 | -17.9% |
| Speedup | — | +17.9% | — |
| Pruning Ratio | — | 48.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 7 | 7 |
| Celle corrette | 6 | 6 |

## Lettura del risultato

A soglia 3 il pruning elimina 12 regole su 25 (48.0%). La Precision passa da 0.8571 a 0.8571, la Recall da 0.0577 a 0.0577, l'F1 da 0.1081 a 0.1081. Il tempo passa da 10.28 s a 8.45 s (Speedup +17.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
