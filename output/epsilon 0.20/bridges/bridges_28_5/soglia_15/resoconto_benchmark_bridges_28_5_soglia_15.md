# Benchmark RENUVER — bridges_28_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 16852 | -1992 (10.6%) |
| Precision | 0.9444 | 0.9444 | +0.0000 |
| Recall | 0.6071 | 0.6071 | +0.0000 |
| F1-Score | 0.7391 | 0.7391 | +0.0000 |
| Tempo (s) | 110.19 | 97.16 | -11.8% |
| Speedup | — | +11.8% | — |
| Pruning Ratio | — | 10.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 18 | 18 |
| Celle corrette | 17 | 17 |

## Lettura del risultato

A soglia 15 il pruning elimina 1992 regole su 18844 (10.6%). La Precision passa da 0.9444 a 0.9444, la Recall da 0.6071 a 0.6071, l'F1 da 0.7391 a 0.7391. Il tempo passa da 110.19 s a 97.16 s (Speedup +11.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
