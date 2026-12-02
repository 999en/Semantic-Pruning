# Benchmark RENUVER — restaurant_155_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 124 | 83 | 33.1% | 0.8462 | 0.8400 | 0.1419 | 0.1355 | 0.2431 | 0.2333 | 74.35 | 30.54 | +58.9% |
| 15 | 1961 | 1171 | 40.3% | 0.4000 | 0.3833 | 0.1548 | 0.1484 | 0.2233 | 0.2140 | 946.44 | 499.95 | +47.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
