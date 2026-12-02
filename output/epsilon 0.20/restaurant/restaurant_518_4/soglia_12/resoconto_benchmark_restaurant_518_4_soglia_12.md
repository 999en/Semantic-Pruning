# Benchmark RENUVER — restaurant_518_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 908 | -354 (28.1%) |
| Precision | 0.7786 | 0.7626 | -0.0160 |
| Recall | 0.2104 | 0.2046 | -0.0058 |
| F1-Score | 0.3313 | 0.3227 | -0.0086 |
| Tempo (s) | 938.50 | 683.36 | -27.2% |
| Speedup | — | +27.2% | — |
| Pruning Ratio | — | 28.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 140 | 139 |
| Celle corrette | 109 | 106 |

## Lettura del risultato

A soglia 12 il pruning elimina 354 regole su 1262 (28.1%). La Precision passa da 0.7786 a 0.7626, la Recall da 0.2104 a 0.2046, l'F1 da 0.3313 a 0.3227. Il tempo passa da 938.50 s a 683.36 s (Speedup +27.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
