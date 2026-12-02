# Benchmark RENUVER — restaurant_2074_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 301 | -144 (32.4%) |
| Precision | 0.5341 | 0.5402 | +0.0061 |
| Recall | 0.0227 | 0.0227 | +0.0000 |
| F1-Score | 0.0435 | 0.0435 | +0.0000 |
| Tempo (s) | 96.05 | 62.08 | -35.4% |
| Speedup | — | +35.4% | — |
| Pruning Ratio | — | 32.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 88 | 87 |
| Celle corrette | 47 | 47 |

## Lettura del risultato

A soglia 9 il pruning elimina 144 regole su 445 (32.4%). La Precision passa da 0.5341 a 0.5402, la Recall da 0.0227 a 0.0227, l'F1 da 0.0435 a 0.0435. Il tempo passa da 96.05 s a 62.08 s (Speedup +35.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
