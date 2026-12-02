# Benchmark RENUVER — bridges_14_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1704 | 6.9% | 1.0000 | 1.0000 | 0.5714 | 0.5714 | 0.7273 | 0.7273 | 8.52 | 8.17 | +4.1% |
| 6 | 5381 | 4761 | 11.5% | 0.9000 | 0.9000 | 0.6429 | 0.6429 | 0.7500 | 0.7500 | 22.12 | 20.77 | +6.1% |
| 9 | 8961 | 7724 | 13.8% | 0.9000 | 0.9000 | 0.6429 | 0.6429 | 0.7500 | 0.7500 | 36.67 | 30.76 | +16.1% |
| 12 | 14711 | 12552 | 14.7% | 0.9000 | 0.9000 | 0.6429 | 0.6429 | 0.7500 | 0.7500 | 56.42 | 43.25 | +23.3% |
| 15 | 18844 | 15859 | 15.8% | 0.8889 | 0.8889 | 0.5714 | 0.5714 | 0.6957 | 0.6957 | 73.79 | 50.99 | +30.9% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
