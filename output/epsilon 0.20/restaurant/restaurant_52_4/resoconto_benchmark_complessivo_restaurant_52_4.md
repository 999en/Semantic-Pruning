# Benchmark RENUVER — restaurant_52_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 19 | 24.0% | 0.5000 | 0.5000 | 0.0192 | 0.0192 | 0.0370 | 0.0370 | 9.01 | 5.82 | +35.4% |
| 6 | 124 | 61 | 50.8% | 0.8571 | 0.8571 | 0.1154 | 0.1154 | 0.2034 | 0.2034 | 43.38 | 29.78 | +31.4% |
| 9 | 445 | 225 | 49.4% | 0.8000 | 0.8000 | 0.1538 | 0.1538 | 0.2581 | 0.2581 | 81.99 | 53.34 | +34.9% |
| 12 | 1262 | 709 | 43.8% | 0.7500 | 0.7500 | 0.2308 | 0.2308 | 0.3529 | 0.3529 | 253.69 | 201.96 | +20.4% |
| 15 | 1961 | 1080 | 44.9% | 0.3000 | 0.2500 | 0.1154 | 0.0962 | 0.1667 | 0.1389 | 394.73 | 248.88 | +37.0% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
