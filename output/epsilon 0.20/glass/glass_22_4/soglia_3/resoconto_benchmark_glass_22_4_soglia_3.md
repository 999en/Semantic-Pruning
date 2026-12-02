# Benchmark RENUVER — glass_22_4, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_22_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_22_4.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_22_4_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1277 | -234 (15.5%) |
| Precision | 0.5000 | 0.5000 | +0.0000 |
| Recall | 0.1364 | 0.1364 | +0.0000 |
| F1-Score | 0.2143 | 0.2143 | +0.0000 |
| Tempo (s) | 3.40 | 2.95 | -13.1% |
| Speedup | — | +13.1% | — |
| Pruning Ratio | — | 15.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 22 | 22 |
| Celle imputate | 6 | 6 |
| Celle corrette | 3 | 3 |

## Lettura del risultato

A soglia 3 il pruning elimina 234 regole su 1511 (15.5%). La Precision passa da 0.5000 a 0.5000, la Recall da 0.1364 a 0.1364, l'F1 da 0.2143 a 0.2143. Il tempo passa da 3.40 s a 2.95 s (Speedup +13.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
