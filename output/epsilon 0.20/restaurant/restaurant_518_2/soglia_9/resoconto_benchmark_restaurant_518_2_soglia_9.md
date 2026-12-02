# Benchmark RENUVER — restaurant_518_2, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_2.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_2_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 320 | -125 (28.1%) |
| Precision | 0.8169 | 0.8154 | -0.0015 |
| Recall | 0.1120 | 0.1023 | -0.0097 |
| F1-Score | 0.1969 | 0.1818 | -0.0151 |
| Tempo (s) | 141.74 | 62.11 | -56.2% |
| Speedup | — | +56.2% | — |
| Pruning Ratio | — | 28.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 71 | 65 |
| Celle corrette | 58 | 53 |

## Lettura del risultato

A soglia 9 il pruning elimina 125 regole su 445 (28.1%). La Precision passa da 0.8169 a 0.8154, la Recall da 0.1120 a 0.1023, l'F1 da 0.1969 a 0.1818. Il tempo passa da 141.74 s a 62.11 s (Speedup +56.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
