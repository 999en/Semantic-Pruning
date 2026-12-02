# Benchmark RENUVER — bridges_70_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 11775 | -2936 (20.0%) |
| Precision | 0.8919 | 0.8919 | +0.0000 |
| Recall | 0.4714 | 0.4714 | +0.0000 |
| F1-Score | 0.6168 | 0.6168 | +0.0000 |
| Tempo (s) | 155.47 | 135.81 | -12.6% |
| Speedup | — | +12.6% | — |
| Pruning Ratio | — | 20.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 37 | 37 |
| Celle corrette | 33 | 33 |

## Lettura del risultato

A soglia 12 il pruning elimina 2936 regole su 14711 (20.0%). La Precision passa da 0.8919 a 0.8919, la Recall da 0.4714 a 0.4714, l'F1 da 0.6168 a 0.6168. Il tempo passa da 155.47 s a 135.81 s (Speedup +12.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
