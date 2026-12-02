# Benchmark RENUVER — bridges_14_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1757 | 4.0% | 1.0000 | 1.0000 | 0.3571 | 0.3571 | 0.5263 | 0.5263 | 8.49 | 8.28 | +2.4% |
| 6 | 5381 | 4795 | 10.9% | 0.8750 | 0.8750 | 0.5000 | 0.5000 | 0.6364 | 0.6364 | 25.35 | 23.01 | +9.2% |
| 9 | 8961 | 7729 | 13.7% | 0.8182 | 0.8182 | 0.6429 | 0.6429 | 0.7200 | 0.7200 | 45.51 | 42.78 | +6.0% |
| 12 | 14711 | 12496 | 15.1% | 0.8000 | 0.8000 | 0.5714 | 0.5714 | 0.6667 | 0.6667 | 87.59 | 80.12 | +8.5% |
| 15 | 18844 | 15968 | 15.3% | 0.8889 | 0.9000 | 0.5714 | 0.6429 | 0.6957 | 0.7500 | 130.64 | 114.89 | +12.1% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
