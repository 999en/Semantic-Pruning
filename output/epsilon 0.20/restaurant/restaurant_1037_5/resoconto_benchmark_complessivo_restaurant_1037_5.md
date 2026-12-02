# Benchmark RENUVER — restaurant_1037_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 22 | 12.0% | 0.7143 | 0.7143 | 0.0338 | 0.0338 | 0.0645 | 0.0645 | 10.21 | 9.07 | +11.1% |
| 6 | 124 | 81 | 34.7% | 0.6854 | 0.6818 | 0.0588 | 0.0579 | 0.1083 | 0.1067 | 43.71 | 23.14 | +47.1% |
| 9 | 445 | 292 | 34.4% | 0.7519 | 0.7500 | 0.0935 | 0.0926 | 0.1664 | 0.1648 | 133.59 | 66.66 | +50.1% |
| 12 | 1262 | 844 | 33.1% | 0.7048 | 0.6996 | 0.1842 | 0.1842 | 0.2920 | 0.2916 | 1160.85 | 795.12 | +31.5% |
| 15 | 1961 | 1326 | 32.4% | 0.4971 | 0.4886 | 0.1668 | 0.1649 | 0.2498 | 0.2466 | 2138.29 | 1503.22 | +29.7% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
