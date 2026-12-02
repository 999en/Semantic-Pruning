# Benchmark RENUVER — bridges_42_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1538 | 16.0% | 1.0000 | 1.0000 | 0.5000 | 0.4524 | 0.6667 | 0.6230 | 9.57 | 7.85 | +17.9% |
| 6 | 5381 | 4172 | 22.5% | 0.9167 | 0.9130 | 0.5238 | 0.5000 | 0.6667 | 0.6462 | 29.88 | 22.60 | +24.4% |
| 9 | 8961 | 6736 | 24.8% | 0.8800 | 0.9167 | 0.5238 | 0.5238 | 0.6567 | 0.6667 | 61.24 | 44.29 | +27.7% |
| 12 | 14711 | 10349 | 29.7% | 0.8750 | 0.9200 | 0.5000 | 0.5476 | 0.6364 | 0.6866 | 102.60 | 69.80 | +32.0% |
| 15 | 18844 | 12921 | 31.4% | 0.8750 | 0.8800 | 0.5000 | 0.5238 | 0.6364 | 0.6567 | 136.88 | 87.23 | +36.3% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
