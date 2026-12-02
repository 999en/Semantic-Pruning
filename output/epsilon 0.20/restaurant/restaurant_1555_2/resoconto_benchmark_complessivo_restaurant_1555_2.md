# Benchmark RENUVER — restaurant_1555_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 19 | 24.0% | 0.5439 | 0.5357 | 0.0199 | 0.0193 | 0.0385 | 0.0372 | 8.74 | 7.46 | +14.7% |
| 6 | 124 | 69 | 44.4% | 0.6061 | 0.5979 | 0.0386 | 0.0373 | 0.0726 | 0.0702 | 37.42 | 14.85 | +60.3% |
| 9 | 445 | 247 | 44.5% | 0.5878 | 0.5814 | 0.0495 | 0.0482 | 0.0913 | 0.0891 | 108.60 | 43.61 | +59.8% |
| 12 | 1262 | 786 | 37.7% | 0.6484 | 0.6519 | 0.1601 | 0.1614 | 0.2568 | 0.2588 | 1089.77 | 695.87 | +36.1% |
| 15 | 1961 | 1216 | 38.0% | 0.5202 | 0.5184 | 0.1743 | 0.1723 | 0.2611 | 0.2587 | 2164.32 | 1326.62 | +38.7% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
