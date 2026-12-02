# Benchmark RENUVER — glass_64_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_64_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_64_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_12_glass.csv`
- RFD potate: `rfd_potate_glass_64_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18747 | 10706 | -8041 (42.9%) |
| Precision | 0.5500 | 0.5500 | +0.0000 |
| Recall | 0.1719 | 0.1719 | +0.0000 |
| F1-Score | 0.2619 | 0.2619 | +0.0000 |
| Tempo (s) | 16.07 | 11.64 | -27.5% |
| Speedup | — | +27.5% | — |
| Pruning Ratio | — | 42.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 64 | 64 |
| Celle imputate | 20 | 20 |
| Celle corrette | 11 | 11 |

## Lettura del risultato

A soglia 12 il pruning elimina 8041 regole su 18747 (42.9%). La Precision passa da 0.5500 a 0.5500, la Recall da 0.1719 a 0.1719, l'F1 da 0.2619 a 0.2619. Il tempo passa da 16.07 s a 11.64 s (Speedup +27.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
