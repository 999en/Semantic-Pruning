# Benchmark RENUVER — restaurant_1555_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 22 | 12.0% | 0.6441 | 0.6441 | 0.0244 | 0.0244 | 0.0471 | 0.0471 | 8.95 | 8.30 | +7.2% |
| 6 | 124 | 82 | 33.9% | 0.6875 | 0.6739 | 0.0424 | 0.0399 | 0.0800 | 0.0753 | 39.52 | 25.20 | +36.2% |
| 9 | 445 | 267 | 40.0% | 0.6667 | 0.6496 | 0.0514 | 0.0489 | 0.0955 | 0.0909 | 116.42 | 60.62 | +47.9% |
| 12 | 1262 | 844 | 33.1% | 0.6760 | 0.6648 | 0.1556 | 0.1518 | 0.2530 | 0.2471 | 1163.22 | 821.73 | +29.4% |
| 15 | 1961 | 1260 | 35.7% | 0.4634 | 0.4632 | 0.1505 | 0.1498 | 0.2272 | 0.2264 | 2502.58 | 1542.71 | +38.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
