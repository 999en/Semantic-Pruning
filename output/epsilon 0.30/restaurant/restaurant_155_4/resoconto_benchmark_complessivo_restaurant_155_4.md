# Benchmark RENUVER — restaurant_155_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 124 | 97 | 21.8% | 0.8148 | 0.8077 | 0.1419 | 0.1355 | 0.2418 | 0.2320 | 72.19 | 49.88 | +30.9% |
| 15 | 1961 | 1204 | 38.6% | 0.2364 | 0.2500 | 0.0839 | 0.0903 | 0.1238 | 0.1327 | 1627.51 | 952.00 | +41.5% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
