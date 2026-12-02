# Benchmark RENUVER — restaurant_104_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 95 | -29 (23.4%) |
| Precision | 0.9412 | 0.9412 | +0.0000 |
| Recall | 0.1538 | 0.1538 | +0.0000 |
| F1-Score | 0.2645 | 0.2645 | +0.0000 |
| Tempo (s) | 48.15 | 27.44 | -43.0% |
| Speedup | — | +43.0% | — |
| Pruning Ratio | — | 23.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 17 | 17 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 6 il pruning elimina 29 regole su 124 (23.4%). La Precision passa da 0.9412 a 0.9412, la Recall da 0.1538 a 0.1538, l'F1 da 0.2645 a 0.2645. Il tempo passa da 48.15 s a 27.44 s (Speedup +43.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
