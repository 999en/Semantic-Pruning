# Benchmark RENUVER — bridges_28_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9 | 8961 | 7663 | 14.5% | 0.9000 | 0.9000 | 0.6429 | 0.6429 | 0.7500 | 0.7500 | 128.18 | 119.33 | +6.9% |
| 15 | 18844 | 15996 | 15.1% | 0.8421 | 0.8889 | 0.5714 | 0.5714 | 0.6809 | 0.6957 | 251.47 | 219.26 | +12.8% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
