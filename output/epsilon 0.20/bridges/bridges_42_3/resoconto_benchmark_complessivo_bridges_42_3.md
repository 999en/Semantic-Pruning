# Benchmark RENUVER — bridges_42_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1398 | 23.6% | 1.0000 | 1.0000 | 0.5238 | 0.5238 | 0.6875 | 0.6875 | 11.23 | 7.86 | +30.0% |
| 6 | 5381 | 3688 | 31.5% | 0.9231 | 0.9231 | 0.5714 | 0.5714 | 0.7059 | 0.7059 | 33.57 | 22.43 | +33.2% |
| 9 | 8961 | 5934 | 33.8% | 0.8966 | 0.9310 | 0.6190 | 0.6429 | 0.7324 | 0.7606 | 66.72 | 44.17 | +33.8% |
| 12 | 14711 | 9422 | 36.0% | 0.8966 | 0.8966 | 0.6190 | 0.6190 | 0.7324 | 0.7324 | 122.03 | 83.51 | +31.6% |
| 15 | 18844 | 11952 | 36.6% | 0.9333 | 0.9667 | 0.6667 | 0.6905 | 0.7778 | 0.8056 | 214.87 | 156.01 | +27.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
