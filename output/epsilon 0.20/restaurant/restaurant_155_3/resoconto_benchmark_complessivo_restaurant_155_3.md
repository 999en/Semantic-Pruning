# Benchmark RENUVER — restaurant_155_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 20 | 20.0% | 0.9167 | 0.9091 | 0.0710 | 0.0645 | 0.1317 | 0.1205 | 8.45 | 6.81 | +19.4% |
| 6 | 124 | 85 | 31.5% | 0.8462 | 0.8462 | 0.1419 | 0.1419 | 0.2431 | 0.2431 | 42.47 | 22.10 | +48.0% |
| 9 | 445 | 302 | 32.1% | 0.9444 | 0.9189 | 0.2194 | 0.2194 | 0.3560 | 0.3542 | 96.01 | 43.97 | +54.2% |
| 12 | 1262 | 873 | 30.8% | 0.9000 | 0.8627 | 0.2903 | 0.2839 | 0.4390 | 0.4272 | 396.60 | 282.51 | +28.8% |
| 15 | 1961 | 1344 | 31.5% | 0.4000 | 0.3934 | 0.1548 | 0.1548 | 0.2233 | 0.2222 | 642.40 | 419.45 | +34.7% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
