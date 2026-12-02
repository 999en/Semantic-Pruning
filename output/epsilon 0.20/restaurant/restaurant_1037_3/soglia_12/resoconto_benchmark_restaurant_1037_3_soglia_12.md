# Benchmark RENUVER — restaurant_1037_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 872 | -390 (30.9%) |
| Precision | 0.6516 | 0.6399 | -0.0117 |
| Recall | 0.1803 | 0.1765 | -0.0039 |
| F1-Score | 0.2825 | 0.2766 | -0.0058 |
| Tempo (s) | 1234.70 | 882.60 | -28.5% |
| Speedup | — | +28.5% | — |
| Pruning Ratio | — | 30.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 287 | 286 |
| Celle corrette | 187 | 183 |

## Lettura del risultato

A soglia 12 il pruning elimina 390 regole su 1262 (30.9%). La Precision passa da 0.6516 a 0.6399, la Recall da 0.1803 a 0.1765, l'F1 da 0.2825 a 0.2766. Il tempo passa da 1234.70 s a 882.60 s (Speedup +28.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
