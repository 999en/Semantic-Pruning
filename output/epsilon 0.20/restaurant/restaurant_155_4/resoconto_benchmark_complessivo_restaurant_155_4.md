# Benchmark RENUVER — restaurant_155_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 22 | 12.0% | 0.6667 | 0.6667 | 0.0387 | 0.0387 | 0.0732 | 0.0732 | 10.25 | 9.29 | +9.4% |
| 6 | 124 | 99 | 20.2% | 0.8148 | 0.8148 | 0.1419 | 0.1419 | 0.2418 | 0.2418 | 51.39 | 39.22 | +23.7% |
| 9 | 445 | 322 | 27.6% | 0.8889 | 0.8889 | 0.1548 | 0.1548 | 0.2637 | 0.2637 | 112.03 | 75.42 | +32.7% |
| 12 | 1262 | 947 | 25.0% | 0.6818 | 0.6591 | 0.1935 | 0.1871 | 0.3015 | 0.2915 | 496.75 | 400.70 | +19.3% |
| 15 | 1961 | 1378 | 29.7% | 0.2364 | 0.2364 | 0.0839 | 0.0839 | 0.1238 | 0.1238 | 944.18 | 538.30 | +43.0% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
