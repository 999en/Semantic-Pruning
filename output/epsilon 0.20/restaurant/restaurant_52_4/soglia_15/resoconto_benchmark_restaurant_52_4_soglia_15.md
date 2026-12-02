# Benchmark RENUVER — restaurant_52_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1080 | -881 (44.9%) |
| Precision | 0.3000 | 0.2500 | -0.0500 |
| Recall | 0.1154 | 0.0962 | -0.0192 |
| F1-Score | 0.1667 | 0.1389 | -0.0278 |
| Tempo (s) | 394.73 | 248.88 | -37.0% |
| Speedup | — | +37.0% | — |
| Pruning Ratio | — | 44.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 20 | 20 |
| Celle corrette | 6 | 5 |

## Lettura del risultato

A soglia 15 il pruning elimina 881 regole su 1961 (44.9%). La Precision passa da 0.3000 a 0.2500, la Recall da 0.1154 a 0.0962, l'F1 da 0.1667 a 0.1389. Il tempo passa da 394.73 s a 248.88 s (Speedup +37.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
