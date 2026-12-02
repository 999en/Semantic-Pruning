# Benchmark RENUVER — restaurant_518_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 288 | -157 (35.3%) |
| Precision | 0.9186 | 0.9186 | +0.0000 |
| Recall | 0.1525 | 0.1525 | +0.0000 |
| F1-Score | 0.2616 | 0.2616 | +0.0000 |
| Tempo (s) | 156.73 | 76.72 | -51.0% |
| Speedup | — | +51.0% | — |
| Pruning Ratio | — | 35.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 86 | 86 |
| Celle corrette | 79 | 79 |

## Lettura del risultato

A soglia 9 il pruning elimina 157 regole su 445 (35.3%). La Precision passa da 0.9186 a 0.9186, la Recall da 0.1525 a 0.1525, l'F1 da 0.2616 a 0.2616. Il tempo passa da 156.73 s a 76.72 s (Speedup +51.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
