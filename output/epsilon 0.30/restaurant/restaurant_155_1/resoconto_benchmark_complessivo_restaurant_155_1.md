# Benchmark RENUVER — restaurant_155_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 124 | 58 | 53.2% | 0.7619 | 0.7619 | 0.1032 | 0.1032 | 0.1818 | 0.1818 | 59.91 | 35.58 | +40.6% |
| 15 | 1961 | 932 | 52.5% | 0.3051 | 0.2881 | 0.1161 | 0.1097 | 0.1682 | 0.1589 | 1414.34 | 847.92 | +40.0% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
