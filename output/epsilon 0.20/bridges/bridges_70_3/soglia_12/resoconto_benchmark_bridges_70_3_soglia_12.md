# Benchmark RENUVER — bridges_70_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 11221 | -3490 (23.7%) |
| Precision | 0.8511 | 0.8723 | +0.0213 |
| Recall | 0.5714 | 0.5857 | +0.0143 |
| F1-Score | 0.6838 | 0.7009 | +0.0171 |
| Tempo (s) | 156.29 | 127.53 | -18.4% |
| Speedup | — | +18.4% | — |
| Pruning Ratio | — | 23.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 47 | 47 |
| Celle corrette | 40 | 41 |

## Lettura del risultato

A soglia 12 il pruning elimina 3490 regole su 14711 (23.7%). La Precision passa da 0.8511 a 0.8723, la Recall da 0.5714 a 0.5857, l'F1 da 0.6838 a 0.7009. Il tempo passa da 156.29 s a 127.53 s (Speedup +18.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
