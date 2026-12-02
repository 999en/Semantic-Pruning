# Benchmark RENUVER — restaurant_52_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 24 | 4.0% | 0.7500 | 0.7500 | 0.0577 | 0.0577 | 0.1071 | 0.1071 | 9.95 | 8.55 | +14.1% |
| 6 | 124 | 84 | 32.3% | 0.5714 | 0.5714 | 0.0769 | 0.0769 | 0.1356 | 0.1356 | 44.39 | 33.73 | +24.0% |
| 9 | 445 | 278 | 37.5% | 0.9091 | 0.9091 | 0.1923 | 0.1923 | 0.3175 | 0.3175 | 82.86 | 54.16 | +34.6% |
| 12 | 1262 | 721 | 42.9% | 0.8750 | 0.8750 | 0.2692 | 0.2692 | 0.4118 | 0.4118 | 189.56 | 150.86 | +20.4% |
| 15 | 1961 | 1127 | 42.5% | 0.4348 | 0.4348 | 0.1923 | 0.1923 | 0.2667 | 0.2667 | 353.18 | 254.03 | +28.1% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
