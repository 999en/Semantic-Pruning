# Benchmark RENUVER — restaurant_155_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 22 | 12.0% | 0.5556 | 0.5556 | 0.0323 | 0.0323 | 0.0610 | 0.0610 | 8.83 | 6.63 | +24.9% |
| 6 | 124 | 77 | 37.9% | 0.7143 | 0.6842 | 0.0968 | 0.0839 | 0.1705 | 0.1494 | 43.37 | 17.02 | +60.8% |
| 9 | 445 | 257 | 42.2% | 0.7667 | 0.7586 | 0.1484 | 0.1419 | 0.2486 | 0.2391 | 112.70 | 34.01 | +69.8% |
| 12 | 1262 | 831 | 34.2% | 0.7708 | 0.7083 | 0.2387 | 0.2194 | 0.3645 | 0.3350 | 377.03 | 224.94 | +40.3% |
| 15 | 1961 | 1246 | 36.5% | 0.3188 | 0.3030 | 0.1419 | 0.1290 | 0.1964 | 0.1810 | 842.42 | 488.89 | +42.0% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
