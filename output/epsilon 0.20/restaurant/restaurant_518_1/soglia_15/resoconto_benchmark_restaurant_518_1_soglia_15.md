# Benchmark RENUVER — restaurant_518_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1295 | -666 (34.0%) |
| Precision | 0.3444 | 0.3333 | -0.0111 |
| Recall | 0.1197 | 0.1158 | -0.0039 |
| F1-Score | 0.1777 | 0.1719 | -0.0057 |
| Tempo (s) | 1960.74 | 1345.12 | -31.4% |
| Speedup | — | +31.4% | — |
| Pruning Ratio | — | 34.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 180 | 180 |
| Celle corrette | 62 | 60 |

## Lettura del risultato

A soglia 15 il pruning elimina 666 regole su 1961 (34.0%). La Precision passa da 0.3444 a 0.3333, la Recall da 0.1197 a 0.1158, l'F1 da 0.1777 a 0.1719. Il tempo passa da 1960.74 s a 1345.12 s (Speedup +31.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
