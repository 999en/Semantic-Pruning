# Benchmark RENUVER — restaurant_2074_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 1046 | -216 (17.1%) |
| Precision | 0.6156 | 0.6152 | -0.0004 |
| Recall | 0.1220 | 0.1210 | -0.0010 |
| F1-Score | 0.2036 | 0.2023 | -0.0014 |
| Tempo (s) | 985.85 | 853.55 | -13.4% |
| Speedup | — | +13.4% | — |
| Pruning Ratio | — | 17.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 411 | 408 |
| Celle corrette | 253 | 251 |

## Lettura del risultato

A soglia 12 il pruning elimina 216 regole su 1262 (17.1%). La Precision passa da 0.6156 a 0.6152, la Recall da 0.1220 a 0.1210, l'F1 da 0.2036 a 0.2023. Il tempo passa da 985.85 s a 853.55 s (Speedup +13.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
