# Benchmark RENUVER — bridges_42_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4117 | -1264 (23.5%) |
| Precision | 0.8800 | 0.8800 | +0.0000 |
| Recall | 0.5238 | 0.5238 | +0.0000 |
| F1-Score | 0.6567 | 0.6567 | +0.0000 |
| Tempo (s) | 31.65 | 22.91 | -27.6% |
| Speedup | — | +27.6% | — |
| Pruning Ratio | — | 23.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 25 | 25 |
| Celle corrette | 22 | 22 |

## Lettura del risultato

A soglia 6 il pruning elimina 1264 regole su 5381 (23.5%). La Precision passa da 0.8800 a 0.8800, la Recall da 0.5238 a 0.5238, l'F1 da 0.6567 a 0.6567. Il tempo passa da 31.65 s a 22.91 s (Speedup +27.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
