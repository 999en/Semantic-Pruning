# Benchmark RENUVER — restaurant_104_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 88 | -36 (29.0%) |
| Precision | 0.9412 | 0.9412 | +0.0000 |
| Recall | 0.1538 | 0.1538 | +0.0000 |
| F1-Score | 0.2645 | 0.2645 | +0.0000 |
| Tempo (s) | 64.43 | 24.00 | -62.8% |
| Speedup | — | +62.8% | — |
| Pruning Ratio | — | 29.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 17 | 17 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 6 il pruning elimina 36 regole su 124 (29.0%). La Precision passa da 0.9412 a 0.9412, la Recall da 0.1538 a 0.1538, l'F1 da 0.2645 a 0.2645. Il tempo passa da 64.43 s a 24.00 s (Speedup +62.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
