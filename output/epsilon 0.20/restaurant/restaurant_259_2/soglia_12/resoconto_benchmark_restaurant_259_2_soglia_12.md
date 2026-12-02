# Benchmark RENUVER — restaurant_259_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 799 | -463 (36.7%) |
| Precision | 0.7910 | 0.7910 | +0.0000 |
| Recall | 0.2046 | 0.2046 | +0.0000 |
| F1-Score | 0.3252 | 0.3252 | +0.0000 |
| Tempo (s) | 606.03 | 426.46 | -29.6% |
| Speedup | — | +29.6% | — |
| Pruning Ratio | — | 36.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 67 | 67 |
| Celle corrette | 53 | 53 |

## Lettura del risultato

A soglia 12 il pruning elimina 463 regole su 1262 (36.7%). La Precision passa da 0.7910 a 0.7910, la Recall da 0.2046 a 0.2046, l'F1 da 0.3252 a 0.3252. Il tempo passa da 606.03 s a 426.46 s (Speedup +29.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
