# Benchmark RENUVER — restaurant_155_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 18 | 28.0% | 0.6000 | 0.6000 | 0.0387 | 0.0387 | 0.0727 | 0.0727 | 8.79 | 7.67 | +12.8% |
| 6 | 124 | 61 | 50.8% | 0.7619 | 0.7619 | 0.1032 | 0.1032 | 0.1818 | 0.1818 | 42.33 | 21.30 | +49.7% |
| 9 | 445 | 236 | 47.0% | 0.7586 | 0.7586 | 0.1419 | 0.1419 | 0.2391 | 0.2391 | 89.31 | 47.50 | +46.8% |
| 12 | 1262 | 759 | 39.9% | 0.7727 | 0.7111 | 0.2194 | 0.2065 | 0.3417 | 0.3200 | 419.97 | 294.08 | +30.0% |
| 15 | 1961 | 1146 | 41.6% | 0.3051 | 0.3051 | 0.1161 | 0.1161 | 0.1682 | 0.1682 | 692.93 | 430.84 | +37.8% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
