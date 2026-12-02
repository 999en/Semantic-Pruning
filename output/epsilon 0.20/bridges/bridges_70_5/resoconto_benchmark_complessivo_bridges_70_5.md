# Benchmark RENUVER — bridges_70_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1577 | 13.8% | 1.0000 | 1.0000 | 0.4000 | 0.3857 | 0.5714 | 0.5567 | 11.39 | 9.95 | +12.6% |
| 6 | 5381 | 4177 | 22.4% | 0.9500 | 0.9268 | 0.5429 | 0.5429 | 0.6909 | 0.6847 | 47.63 | 35.08 | +26.3% |
| 9 | 8961 | 6352 | 29.1% | 0.8780 | 0.8750 | 0.5143 | 0.5000 | 0.6486 | 0.6364 | 87.96 | 59.52 | +32.3% |
| 12 | 14711 | 9998 | 32.0% | 0.9048 | 0.9268 | 0.5429 | 0.5429 | 0.6786 | 0.6847 | 161.25 | 108.36 | +32.8% |
| 15 | 18844 | 12486 | 33.7% | 0.9070 | 0.9302 | 0.5571 | 0.5714 | 0.6903 | 0.7080 | 232.65 | 156.36 | +32.8% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
