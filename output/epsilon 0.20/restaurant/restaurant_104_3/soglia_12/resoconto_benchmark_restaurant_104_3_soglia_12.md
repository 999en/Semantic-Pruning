# Benchmark RENUVER — restaurant_104_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 807 | -455 (36.1%) |
| Precision | 0.8148 | 0.8148 | +0.0000 |
| Recall | 0.2115 | 0.2115 | +0.0000 |
| F1-Score | 0.3359 | 0.3359 | +0.0000 |
| Tempo (s) | 353.91 | 270.82 | -23.5% |
| Speedup | — | +23.5% | — |
| Pruning Ratio | — | 36.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 27 | 27 |
| Celle corrette | 22 | 22 |

## Lettura del risultato

A soglia 12 il pruning elimina 455 regole su 1262 (36.1%). La Precision passa da 0.8148 a 0.8148, la Recall da 0.2115 a 0.2115, l'F1 da 0.3359 a 0.3359. Il tempo passa da 353.91 s a 270.82 s (Speedup +23.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
