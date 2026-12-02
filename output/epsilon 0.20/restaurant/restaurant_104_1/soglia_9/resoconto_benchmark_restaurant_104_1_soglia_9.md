# Benchmark RENUVER — restaurant_104_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 314 | -131 (29.4%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.2019 | 0.2019 | +0.0000 |
| F1-Score | 0.3360 | 0.3360 | +0.0000 |
| Tempo (s) | 98.96 | 43.60 | -55.9% |
| Speedup | — | +55.9% | — |
| Pruning Ratio | — | 29.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 21 | 21 |
| Celle corrette | 21 | 21 |

## Lettura del risultato

A soglia 9 il pruning elimina 131 regole su 445 (29.4%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.2019 a 0.2019, l'F1 da 0.3360 a 0.3360. Il tempo passa da 98.96 s a 43.60 s (Speedup +55.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
