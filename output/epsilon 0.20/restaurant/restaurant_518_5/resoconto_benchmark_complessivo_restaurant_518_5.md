# Benchmark RENUVER — restaurant_518_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 23 | 8.0% | 0.6800 | 0.6800 | 0.0328 | 0.0328 | 0.0626 | 0.0626 | 9.49 | 8.69 | +8.4% |
| 6 | 124 | 73 | 41.1% | 0.7407 | 0.7407 | 0.0772 | 0.0772 | 0.1399 | 0.1399 | 45.10 | 23.86 | +47.1% |
| 9 | 445 | 290 | 34.8% | 0.7901 | 0.7901 | 0.1236 | 0.1236 | 0.2137 | 0.2137 | 123.79 | 68.61 | +44.6% |
| 12 | 1262 | 860 | 31.9% | 0.7246 | 0.7007 | 0.1931 | 0.1853 | 0.3049 | 0.2931 | 939.66 | 708.84 | +24.6% |
| 15 | 1961 | 1314 | 33.0% | 0.3892 | 0.3817 | 0.1390 | 0.1371 | 0.2048 | 0.2017 | 1789.74 | 1243.12 | +30.5% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
