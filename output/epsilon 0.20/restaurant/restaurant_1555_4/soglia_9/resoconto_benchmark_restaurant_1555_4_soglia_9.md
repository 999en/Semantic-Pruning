# Benchmark RENUVER — restaurant_1555_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 244 | -201 (45.2%) |
| Precision | 0.6231 | 0.6538 | +0.0308 |
| Recall | 0.0521 | 0.0547 | +0.0026 |
| F1-Score | 0.0961 | 0.1009 | +0.0047 |
| Tempo (s) | 116.35 | 49.67 | -57.3% |
| Speedup | — | +57.3% | — |
| Pruning Ratio | — | 45.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 130 | 130 |
| Celle corrette | 81 | 85 |

## Lettura del risultato

A soglia 9 il pruning elimina 201 regole su 445 (45.2%). La Precision passa da 0.6231 a 0.6538, la Recall da 0.0521 a 0.0547, l'F1 da 0.0961 a 0.1009. Il tempo passa da 116.35 s a 49.67 s (Speedup +57.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
