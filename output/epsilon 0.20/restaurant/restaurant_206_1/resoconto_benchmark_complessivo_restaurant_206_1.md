# Benchmark RENUVER — restaurant_206_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 19 | 24.0% | 0.8000 | 0.8000 | 0.0583 | 0.0583 | 0.1086 | 0.1086 | 11.83 | 9.81 | +17.0% |
| 6 | 124 | 60 | 51.6% | 0.7000 | 0.7000 | 0.1019 | 0.1019 | 0.1780 | 0.1780 | 60.79 | 13.55 | +77.7% |
| 9 | 445 | 240 | 46.1% | 0.8065 | 0.8065 | 0.1214 | 0.1214 | 0.2110 | 0.2110 | 121.66 | 32.87 | +73.0% |
| 12 | 1262 | 804 | 36.3% | 0.8182 | 0.8182 | 0.2184 | 0.2184 | 0.3448 | 0.3448 | 669.95 | 415.35 | +38.0% |
| 15 | 1961 | 1237 | 36.9% | 0.3462 | 0.3544 | 0.1311 | 0.1359 | 0.1901 | 0.1965 | 1160.64 | 711.82 | +38.7% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
