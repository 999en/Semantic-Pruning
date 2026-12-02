# Benchmark RENUVER — restaurant_206_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 17 | 32.0% | 0.7143 | 0.7143 | 0.0728 | 0.0728 | 0.1322 | 0.1322 | 11.28 | 9.77 | +13.3% |
| 6 | 124 | 68 | 45.2% | 0.8000 | 0.8000 | 0.1359 | 0.1359 | 0.2324 | 0.2324 | 54.75 | 25.22 | +53.9% |
| 9 | 445 | 226 | 49.2% | 0.8571 | 0.8571 | 0.1748 | 0.1748 | 0.2903 | 0.2903 | 123.26 | 43.46 | +64.7% |
| 12 | 1262 | 764 | 39.5% | 0.7727 | 0.7424 | 0.2476 | 0.2379 | 0.3750 | 0.3603 | 556.24 | 331.72 | +40.4% |
| 15 | 1961 | 1166 | 40.5% | 0.4138 | 0.4045 | 0.1748 | 0.1748 | 0.2457 | 0.2441 | 1052.17 | 582.70 | +44.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
