# Benchmark RENUVER — restaurant_259_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 828 | -434 (34.4%) |
| Precision | 0.8088 | 0.8088 | +0.0000 |
| Recall | 0.2124 | 0.2124 | +0.0000 |
| F1-Score | 0.3364 | 0.3364 | +0.0000 |
| Tempo (s) | 554.74 | 402.23 | -27.5% |
| Speedup | — | +27.5% | — |
| Pruning Ratio | — | 34.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 68 | 68 |
| Celle corrette | 55 | 55 |

## Lettura del risultato

A soglia 12 il pruning elimina 434 regole su 1262 (34.4%). La Precision passa da 0.8088 a 0.8088, la Recall da 0.2124 a 0.2124, l'F1 da 0.3364 a 0.3364. Il tempo passa da 554.74 s a 402.23 s (Speedup +27.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
