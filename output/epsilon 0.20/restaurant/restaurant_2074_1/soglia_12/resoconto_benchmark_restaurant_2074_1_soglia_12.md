# Benchmark RENUVER — restaurant_2074_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 898 | -364 (28.8%) |
| Precision | 0.6169 | 0.6095 | -0.0075 |
| Recall | 0.1196 | 0.1181 | -0.0014 |
| F1-Score | 0.2003 | 0.1979 | -0.0024 |
| Tempo (s) | 932.10 | 771.21 | -17.3% |
| Speedup | — | +17.3% | — |
| Pruning Ratio | — | 28.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 402 | 402 |
| Celle corrette | 248 | 245 |

## Lettura del risultato

A soglia 12 il pruning elimina 364 regole su 1262 (28.8%). La Precision passa da 0.6169 a 0.6095, la Recall da 0.1196 a 0.1181, l'F1 da 0.2003 a 0.1979. Il tempo passa da 932.10 s a 771.21 s (Speedup +17.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
