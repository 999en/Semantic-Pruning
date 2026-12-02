# Benchmark RENUVER — bridges_28_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 15921 | -2923 (15.5%) |
| Precision | 0.9048 | 0.9048 | +0.0000 |
| Recall | 0.6786 | 0.6786 | +0.0000 |
| F1-Score | 0.7755 | 0.7755 | +0.0000 |
| Tempo (s) | 192.02 | 165.79 | -13.7% |
| Speedup | — | +13.7% | — |
| Pruning Ratio | — | 15.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 21 | 21 |
| Celle corrette | 19 | 19 |

## Lettura del risultato

A soglia 15 il pruning elimina 2923 regole su 18844 (15.5%). La Precision passa da 0.9048 a 0.9048, la Recall da 0.6786 a 0.6786, l'F1 da 0.7755 a 0.7755. Il tempo passa da 192.02 s a 165.79 s (Speedup +13.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
