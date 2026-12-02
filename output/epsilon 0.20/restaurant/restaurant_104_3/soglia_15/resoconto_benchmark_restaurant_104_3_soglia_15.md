# Benchmark RENUVER — restaurant_104_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1254 | -707 (36.1%) |
| Precision | 0.4857 | 0.4722 | -0.0135 |
| Recall | 0.1635 | 0.1635 | +0.0000 |
| F1-Score | 0.2446 | 0.2429 | -0.0017 |
| Tempo (s) | 618.07 | 482.89 | -21.9% |
| Speedup | — | +21.9% | — |
| Pruning Ratio | — | 36.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 35 | 36 |
| Celle corrette | 17 | 17 |

## Lettura del risultato

A soglia 15 il pruning elimina 707 regole su 1961 (36.1%). La Precision passa da 0.4857 a 0.4722, la Recall da 0.1635 a 0.1635, l'F1 da 0.2446 a 0.2429. Il tempo passa da 618.07 s a 482.89 s (Speedup +21.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
