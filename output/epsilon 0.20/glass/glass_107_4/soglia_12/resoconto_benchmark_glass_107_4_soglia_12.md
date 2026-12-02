# Benchmark RENUVER — glass_107_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_107_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_107_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_107_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 7870 | -10877 (58.0%) |
| Precision | 0.6429 | 0.6429 | +0.0000 |
| Recall | 0.1682 | 0.1682 | +0.0000 |
| F1-Score | 0.2667 | 0.2667 | +0.0000 |
| Tempo (s) | 18.66 | 11.95 | -35.9% |
| Speedup | — | +35.9% | — |
| Pruning Ratio | — | 58.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 107 | 107 |
| Celle imputate | 28 | 28 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 12 il pruning elimina 10877 regole su 18747 (58.0%). La Precision passa da 0.6429 a 0.6429, la Recall da 0.1682 a 0.1682, l'F1 da 0.2667 a 0.2667. Il tempo passa da 18.66 s a 11.95 s (Speedup +35.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
