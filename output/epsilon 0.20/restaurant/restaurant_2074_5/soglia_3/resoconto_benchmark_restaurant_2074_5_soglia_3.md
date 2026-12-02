# Benchmark RENUVER — restaurant_2074_5, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_5.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_5_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 16 | -9 (36.0%) |
| Precision | 0.5490 | 0.5490 | +0.0000 |
| Recall | 0.0135 | 0.0135 | +0.0000 |
| F1-Score | 0.0264 | 0.0264 | +0.0000 |
| Tempo (s) | 8.43 | 7.96 | -5.5% |
| Speedup | — | +5.5% | — |
| Pruning Ratio | — | 36.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 51 | 51 |
| Celle corrette | 28 | 28 |

## Lettura del risultato

A soglia 3 il pruning elimina 9 regole su 25 (36.0%). La Precision passa da 0.5490 a 0.5490, la Recall da 0.0135 a 0.0135, l'F1 da 0.0264 a 0.0264. Il tempo passa da 8.43 s a 7.96 s (Speedup +5.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
