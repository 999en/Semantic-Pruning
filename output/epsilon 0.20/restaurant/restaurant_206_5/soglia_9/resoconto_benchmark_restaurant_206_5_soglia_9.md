# Benchmark RENUVER — restaurant_206_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 277 | -168 (37.8%) |
| Precision | 0.8095 | 0.8095 | +0.0000 |
| Recall | 0.1650 | 0.1650 | +0.0000 |
| F1-Score | 0.2742 | 0.2742 | +0.0000 |
| Tempo (s) | 121.34 | 42.07 | -65.3% |
| Speedup | — | +65.3% | — |
| Pruning Ratio | — | 37.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 42 | 42 |
| Celle corrette | 34 | 34 |

## Lettura del risultato

A soglia 9 il pruning elimina 168 regole su 445 (37.8%). La Precision passa da 0.8095 a 0.8095, la Recall da 0.1650 a 0.1650, l'F1 da 0.2742 a 0.2742. Il tempo passa da 121.34 s a 42.07 s (Speedup +65.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
