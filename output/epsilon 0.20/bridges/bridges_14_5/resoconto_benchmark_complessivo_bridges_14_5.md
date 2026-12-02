# Benchmark RENUVER — bridges_14_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1776 | 3.0% | 1.0000 | 1.0000 | 0.3571 | 0.3571 | 0.5263 | 0.5263 | 8.21 | 7.89 | +3.9% |
| 6 | 5381 | 5009 | 6.9% | 1.0000 | 1.0000 | 0.5000 | 0.5000 | 0.6667 | 0.6667 | 24.17 | 22.77 | +5.8% |
| 9 | 8961 | 8071 | 9.9% | 1.0000 | 1.0000 | 0.5000 | 0.5000 | 0.6667 | 0.6667 | 39.82 | 36.28 | +8.9% |
| 12 | 14711 | 13244 | 10.0% | 1.0000 | 1.0000 | 0.5714 | 0.5714 | 0.7273 | 0.7273 | 63.77 | 61.74 | +3.2% |
| 15 | 18844 | 16902 | 10.3% | 1.0000 | 1.0000 | 0.5714 | 0.5714 | 0.7273 | 0.7273 | 81.31 | 79.30 | +2.5% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
