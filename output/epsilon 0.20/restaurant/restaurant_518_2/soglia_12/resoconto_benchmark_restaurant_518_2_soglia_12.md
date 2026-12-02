# Benchmark RENUVER — restaurant_518_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 912 | -350 (27.7%) |
| Precision | 0.7754 | 0.7609 | -0.0145 |
| Recall | 0.2066 | 0.2027 | -0.0039 |
| F1-Score | 0.3262 | 0.3201 | -0.0061 |
| Tempo (s) | 1109.60 | 814.47 | -26.6% |
| Speedup | — | +26.6% | — |
| Pruning Ratio | — | 27.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 138 | 138 |
| Celle corrette | 107 | 105 |

## Lettura del risultato

A soglia 12 il pruning elimina 350 regole su 1262 (27.7%). La Precision passa da 0.7754 a 0.7609, la Recall da 0.2066 a 0.2027, l'F1 da 0.3262 a 0.3201. Il tempo passa da 1109.60 s a 814.47 s (Speedup +26.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
