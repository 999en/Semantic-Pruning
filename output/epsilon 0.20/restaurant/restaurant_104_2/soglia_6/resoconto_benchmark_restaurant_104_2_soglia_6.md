# Benchmark RENUVER — restaurant_104_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 52 | -72 (58.1%) |
| Precision | 0.8125 | 0.8125 | +0.0000 |
| Recall | 0.1250 | 0.1250 | +0.0000 |
| F1-Score | 0.2167 | 0.2167 | +0.0000 |
| Tempo (s) | 51.60 | 15.73 | -69.5% |
| Speedup | — | +69.5% | — |
| Pruning Ratio | — | 58.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 16 | 16 |
| Celle corrette | 13 | 13 |

## Lettura del risultato

A soglia 6 il pruning elimina 72 regole su 124 (58.1%). La Precision passa da 0.8125 a 0.8125, la Recall da 0.1250 a 0.1250, l'F1 da 0.2167 a 0.2167. Il tempo passa da 51.60 s a 15.73 s (Speedup +69.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
