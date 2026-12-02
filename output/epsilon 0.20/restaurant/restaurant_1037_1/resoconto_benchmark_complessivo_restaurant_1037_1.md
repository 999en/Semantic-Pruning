# Benchmark RENUVER — restaurant_1037_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 20 | 20.0% | 0.6552 | 0.6552 | 0.0366 | 0.0366 | 0.0694 | 0.0694 | 9.99 | 8.29 | +17.1% |
| 6 | 124 | 72 | 41.9% | 0.6633 | 0.6633 | 0.0627 | 0.0627 | 0.1145 | 0.1145 | 45.67 | 19.96 | +56.3% |
| 9 | 445 | 260 | 41.6% | 0.7063 | 0.6953 | 0.0858 | 0.0858 | 0.1531 | 0.1528 | 140.25 | 58.70 | +58.1% |
| 12 | 1262 | 829 | 34.3% | 0.6473 | 0.6136 | 0.1823 | 0.1745 | 0.2844 | 0.2718 | 1247.59 | 838.82 | +32.8% |
| 15 | 1961 | 1275 | 35.0% | 0.4743 | 0.4704 | 0.1688 | 0.1688 | 0.2489 | 0.2484 | 2356.58 | 1496.75 | +36.5% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
