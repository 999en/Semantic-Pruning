# Benchmark RENUVER — restaurant_104_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 764 | -498 (39.5%) |
| Precision | 0.8485 | 0.8788 | +0.0303 |
| Recall | 0.2692 | 0.2788 | +0.0096 |
| F1-Score | 0.4088 | 0.4234 | +0.0146 |
| Tempo (s) | 318.61 | 158.63 | -50.2% |
| Speedup | — | +50.2% | — |
| Pruning Ratio | — | 39.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 33 | 33 |
| Celle corrette | 28 | 29 |

## Lettura del risultato

A soglia 12 il pruning elimina 498 regole su 1262 (39.5%). La Precision passa da 0.8485 a 0.8788, la Recall da 0.2692 a 0.2788, l'F1 da 0.4088 a 0.4234. Il tempo passa da 318.61 s a 158.63 s (Speedup +50.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
