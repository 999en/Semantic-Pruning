# Benchmark RENUVER — restaurant_518_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 81 | -43 (34.7%) |
| Precision | 0.7167 | 0.6981 | -0.0186 |
| Recall | 0.0830 | 0.0714 | -0.0116 |
| F1-Score | 0.1488 | 0.1296 | -0.0192 |
| Tempo (s) | 56.60 | 19.70 | -65.2% |
| Speedup | — | +65.2% | — |
| Pruning Ratio | — | 34.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 60 | 53 |
| Celle corrette | 43 | 37 |

## Lettura del risultato

A soglia 6 il pruning elimina 43 regole su 124 (34.7%). La Precision passa da 0.7167 a 0.6981, la Recall da 0.0830 a 0.0714, l'F1 da 0.1488 a 0.1296. Il tempo passa da 56.60 s a 19.70 s (Speedup +65.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
