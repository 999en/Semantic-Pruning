# Benchmark RENUVER — restaurant_2074_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 68 | -56 (45.2%) |
| Precision | 0.5949 | 0.6026 | +0.0076 |
| Recall | 0.0227 | 0.0227 | +0.0000 |
| F1-Score | 0.0437 | 0.0437 | +0.0000 |
| Tempo (s) | 37.83 | 27.97 | -26.0% |
| Speedup | — | +26.0% | — |
| Pruning Ratio | — | 45.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 79 | 78 |
| Celle corrette | 47 | 47 |

## Lettura del risultato

A soglia 6 il pruning elimina 56 regole su 124 (45.2%). La Precision passa da 0.5949 a 0.6026, la Recall da 0.0227 a 0.0227, l'F1 da 0.0437 a 0.0437. Il tempo passa da 37.83 s a 27.97 s (Speedup +26.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
