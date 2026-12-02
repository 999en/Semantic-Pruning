# Benchmark RENUVER — restaurant_2074_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 875 | -387 (30.7%) |
| Precision | 0.2467 | 0.2395 | -0.0072 |
| Recall | 0.1075 | 0.1075 | +0.0000 |
| F1-Score | 0.1498 | 0.1484 | -0.0013 |
| Tempo (s) | 2148.77 | 1565.33 | -27.2% |
| Speedup | — | +27.2% | — |
| Pruning Ratio | — | 30.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 904 | 931 |
| Celle corrette | 223 | 223 |

## Lettura del risultato

A soglia 12 il pruning elimina 387 regole su 1262 (30.7%). La Precision passa da 0.2467 a 0.2395, la Recall da 0.1075 a 0.1075, l'F1 da 0.1498 a 0.1484. Il tempo passa da 2148.77 s a 1565.33 s (Speedup +27.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
