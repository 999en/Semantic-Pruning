# Benchmark RENUVER — restaurant_1037_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 882 | -380 (30.1%) |
| Precision | 0.6721 | 0.6656 | -0.0065 |
| Recall | 0.1996 | 0.1977 | -0.0019 |
| F1-Score | 0.3078 | 0.3048 | -0.0030 |
| Tempo (s) | 1202.64 | 840.34 | -30.1% |
| Speedup | — | +30.1% | — |
| Pruning Ratio | — | 30.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 308 | 308 |
| Celle corrette | 207 | 205 |

## Lettura del risultato

A soglia 12 il pruning elimina 380 regole su 1262 (30.1%). La Precision passa da 0.6721 a 0.6656, la Recall da 0.1996 a 0.1977, l'F1 da 0.3078 a 0.3048. Il tempo passa da 1202.64 s a 840.34 s (Speedup +30.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
