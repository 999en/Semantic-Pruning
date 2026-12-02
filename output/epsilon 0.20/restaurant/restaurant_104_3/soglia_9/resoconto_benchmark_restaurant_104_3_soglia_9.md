# Benchmark RENUVER — restaurant_104_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 252 | -193 (43.4%) |
| Precision | 0.9286 | 0.9286 | +0.0000 |
| Recall | 0.1250 | 0.1250 | +0.0000 |
| F1-Score | 0.2203 | 0.2203 | +0.0000 |
| Tempo (s) | 83.63 | 66.86 | -20.0% |
| Speedup | — | +20.0% | — |
| Pruning Ratio | — | 43.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 14 | 14 |
| Celle corrette | 13 | 13 |

## Lettura del risultato

A soglia 9 il pruning elimina 193 regole su 445 (43.4%). La Precision passa da 0.9286 a 0.9286, la Recall da 0.1250 a 0.1250, l'F1 da 0.2203 a 0.2203. Il tempo passa da 83.63 s a 66.86 s (Speedup +20.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
