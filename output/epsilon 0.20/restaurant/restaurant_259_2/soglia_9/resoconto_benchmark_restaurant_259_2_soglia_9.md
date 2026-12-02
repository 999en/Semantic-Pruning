# Benchmark RENUVER — restaurant_259_2, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_2.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_2_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 270 | -175 (39.3%) |
| Precision | 0.7660 | 0.7660 | +0.0000 |
| Recall | 0.1390 | 0.1390 | +0.0000 |
| F1-Score | 0.2353 | 0.2353 | +0.0000 |
| Tempo (s) | 103.70 | 35.76 | -65.5% |
| Speedup | — | +65.5% | — |
| Pruning Ratio | — | 39.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 47 | 47 |
| Celle corrette | 36 | 36 |

## Lettura del risultato

A soglia 9 il pruning elimina 175 regole su 445 (39.3%). La Precision passa da 0.7660 a 0.7660, la Recall da 0.1390 a 0.1390, l'F1 da 0.2353 a 0.2353. Il tempo passa da 103.70 s a 35.76 s (Speedup +65.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
