# Benchmark RENUVER — restaurant_52_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 721 | -541 (42.9%) |
| Precision | 0.8750 | 0.8750 | +0.0000 |
| Recall | 0.2692 | 0.2692 | +0.0000 |
| F1-Score | 0.4118 | 0.4118 | +0.0000 |
| Tempo (s) | 189.56 | 150.86 | -20.4% |
| Speedup | — | +20.4% | — |
| Pruning Ratio | — | 42.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 16 | 16 |
| Celle corrette | 14 | 14 |

## Lettura del risultato

A soglia 12 il pruning elimina 541 regole su 1262 (42.9%). La Precision passa da 0.8750 a 0.8750, la Recall da 0.2692 a 0.2692, l'F1 da 0.4118 a 0.4118. Il tempo passa da 189.56 s a 150.86 s (Speedup +20.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
