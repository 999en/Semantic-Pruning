# Benchmark RENUVER — bridges_14_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1748 | 4.5% | 1.0000 | 1.0000 | 0.5000 | 0.5000 | 0.6667 | 0.6667 | 8.13 | 8.25 | -1.5% |
| 6 | 5381 | 4957 | 7.9% | 1.0000 | 1.0000 | 0.5000 | 0.5000 | 0.6667 | 0.6667 | 22.48 | 21.32 | +5.1% |
| 9 | 8961 | 8136 | 9.2% | 1.0000 | 1.0000 | 0.5000 | 0.5000 | 0.6667 | 0.6667 | 37.79 | 35.83 | +5.2% |
| 12 | 14711 | 13309 | 9.5% | 1.0000 | 1.0000 | 0.5714 | 0.5714 | 0.7273 | 0.7273 | 73.04 | 68.00 | +6.9% |
| 15 | 18844 | 17074 | 9.4% | 0.8750 | 0.8750 | 0.5000 | 0.5000 | 0.6364 | 0.6364 | 119.87 | 114.40 | +4.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
