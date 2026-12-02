# Benchmark RENUVER — bridges_28_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 12955 | -1756 (11.9%) |
| Precision | 0.9474 | 0.8947 | -0.0526 |
| Recall | 0.6429 | 0.6071 | -0.0357 |
| F1-Score | 0.7660 | 0.7234 | -0.0426 |
| Tempo (s) | 78.97 | 70.07 | -11.3% |
| Speedup | — | +11.3% | — |
| Pruning Ratio | — | 11.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 19 | 19 |
| Celle corrette | 18 | 17 |

## Lettura del risultato

A soglia 12 il pruning elimina 1756 regole su 14711 (11.9%). La Precision passa da 0.9474 a 0.8947, la Recall da 0.6429 a 0.6071, l'F1 da 0.7660 a 0.7234. Il tempo passa da 78.97 s a 70.07 s (Speedup +11.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
