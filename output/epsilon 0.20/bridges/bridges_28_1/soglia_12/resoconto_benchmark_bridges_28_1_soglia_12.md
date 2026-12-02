# Benchmark RENUVER — bridges_28_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 12600 | -2111 (14.3%) |
| Precision | 0.9000 | 0.9000 | +0.0000 |
| Recall | 0.6429 | 0.6429 | +0.0000 |
| F1-Score | 0.7500 | 0.7500 | +0.0000 |
| Tempo (s) | 100.16 | 86.71 | -13.4% |
| Speedup | — | +13.4% | — |
| Pruning Ratio | — | 14.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 20 | 20 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 12 il pruning elimina 2111 regole su 14711 (14.3%). La Precision passa da 0.9000 a 0.9000, la Recall da 0.6429 a 0.6429, l'F1 da 0.7500 a 0.7500. Il tempo passa da 100.16 s a 86.71 s (Speedup +13.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
