# Benchmark RENUVER — bridges_28_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1732 | 5.4% | 1.0000 | 1.0000 | 0.3929 | 0.3929 | 0.5641 | 0.5641 | 9.39 | 9.22 | +1.8% |
| 6 | 5381 | 4830 | 10.2% | 0.9375 | 0.9375 | 0.5357 | 0.5357 | 0.6818 | 0.6818 | 28.51 | 25.55 | +10.4% |
| 9 | 8961 | 7698 | 14.1% | 0.9000 | 0.9000 | 0.6429 | 0.6429 | 0.7500 | 0.7500 | 58.15 | 52.70 | +9.4% |
| 12 | 14711 | 12600 | 14.3% | 0.9000 | 0.9000 | 0.6429 | 0.6429 | 0.7500 | 0.7500 | 100.16 | 86.71 | +13.4% |
| 15 | 18844 | 16063 | 14.8% | 0.8421 | 0.8889 | 0.5714 | 0.5714 | 0.6809 | 0.6957 | 160.02 | 140.51 | +12.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
