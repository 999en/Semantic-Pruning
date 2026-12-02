# Benchmark RENUVER — bridges_28_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9 | 8961 | 7400 | 17.4% | 0.9000 | 0.8889 | 0.6429 | 0.5714 | 0.7500 | 0.6957 | 79.69 | 80.09 | -0.5% |
| 15 | 18844 | 15921 | 15.5% | 0.9048 | 0.9048 | 0.6786 | 0.6786 | 0.7755 | 0.7755 | 192.02 | 165.79 | +13.7% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
