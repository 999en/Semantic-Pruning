# Benchmark RENUVER — bridges_28_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 12449 | -2262 (15.4%) |
| Precision | 0.9048 | 0.9048 | +0.0000 |
| Recall | 0.6786 | 0.6786 | +0.0000 |
| F1-Score | 0.7755 | 0.7755 | +0.0000 |
| Tempo (s) | 77.99 | 70.39 | -9.7% |
| Speedup | — | +9.7% | — |
| Pruning Ratio | — | 15.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 21 | 21 |
| Celle corrette | 19 | 19 |

## Lettura del risultato

A soglia 12 il pruning elimina 2262 regole su 14711 (15.4%). La Precision passa da 0.9048 a 0.9048, la Recall da 0.6786 a 0.6786, l'F1 da 0.7755 a 0.7755. Il tempo passa da 77.99 s a 70.39 s (Speedup +9.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
