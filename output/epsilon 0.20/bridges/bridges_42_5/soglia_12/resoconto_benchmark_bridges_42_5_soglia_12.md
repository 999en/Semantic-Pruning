# Benchmark RENUVER — bridges_42_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 12144 | -2567 (17.4%) |
| Precision | 0.8800 | 0.8800 | +0.0000 |
| Recall | 0.5238 | 0.5238 | +0.0000 |
| F1-Score | 0.6567 | 0.6567 | +0.0000 |
| Tempo (s) | 103.00 | 90.62 | -12.0% |
| Speedup | — | +12.0% | — |
| Pruning Ratio | — | 17.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 25 | 25 |
| Celle corrette | 22 | 22 |

## Lettura del risultato

A soglia 12 il pruning elimina 2567 regole su 14711 (17.4%). La Precision passa da 0.8800 a 0.8800, la Recall da 0.5238 a 0.5238, l'F1 da 0.6567 a 0.6567. Il tempo passa da 103.00 s a 90.62 s (Speedup +12.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
