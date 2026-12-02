# Benchmark RENUVER — restaurant_104_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 750 | -512 (40.6%) |
| Precision | 0.8636 | 0.8636 | +0.0000 |
| Recall | 0.1827 | 0.1827 | +0.0000 |
| F1-Score | 0.3016 | 0.3016 | +0.0000 |
| Tempo (s) | 366.71 | 220.32 | -39.9% |
| Speedup | — | +39.9% | — |
| Pruning Ratio | — | 40.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 22 | 22 |
| Celle corrette | 19 | 19 |

## Lettura del risultato

A soglia 12 il pruning elimina 512 regole su 1262 (40.6%). La Precision passa da 0.8636 a 0.8636, la Recall da 0.1827 a 0.1827, l'F1 da 0.3016 a 0.3016. Il tempo passa da 366.71 s a 220.32 s (Speedup +39.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
