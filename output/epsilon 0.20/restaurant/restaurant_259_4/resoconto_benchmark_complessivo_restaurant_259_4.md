# Benchmark RENUVER — restaurant_259_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 20 | 20.0% | 0.7500 | 0.7500 | 0.0579 | 0.0579 | 0.1075 | 0.1075 | 11.35 | 10.35 | +8.8% |
| 6 | 124 | 63 | 49.2% | 0.7609 | 0.7609 | 0.1351 | 0.1351 | 0.2295 | 0.2295 | 57.48 | 19.15 | +66.7% |
| 9 | 445 | 236 | 47.0% | 0.7500 | 0.7500 | 0.1737 | 0.1737 | 0.2821 | 0.2821 | 141.91 | 50.98 | +64.1% |
| 12 | 1262 | 811 | 35.7% | 0.6824 | 0.6824 | 0.2239 | 0.2239 | 0.3372 | 0.3372 | 658.73 | 436.35 | +33.8% |
| 15 | 1961 | 1252 | 36.2% | 0.3333 | 0.3091 | 0.1390 | 0.1313 | 0.1962 | 0.1843 | 1338.22 | 793.39 | +40.7% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
