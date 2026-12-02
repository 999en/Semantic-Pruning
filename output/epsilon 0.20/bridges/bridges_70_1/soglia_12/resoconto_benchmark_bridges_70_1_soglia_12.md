# Benchmark RENUVER — bridges_70_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 10628 | -4083 (27.8%) |
| Precision | 0.8611 | 0.8947 | +0.0336 |
| Recall | 0.4429 | 0.4857 | +0.0429 |
| F1-Score | 0.5849 | 0.6296 | +0.0447 |
| Tempo (s) | 155.48 | 112.86 | -27.4% |
| Speedup | — | +27.4% | — |
| Pruning Ratio | — | 27.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 36 | 38 |
| Celle corrette | 31 | 34 |

## Lettura del risultato

A soglia 12 il pruning elimina 4083 regole su 14711 (27.8%). La Precision passa da 0.8611 a 0.8947, la Recall da 0.4429 a 0.4857, l'F1 da 0.5849 a 0.6296. Il tempo passa da 155.48 s a 112.86 s (Speedup +27.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
