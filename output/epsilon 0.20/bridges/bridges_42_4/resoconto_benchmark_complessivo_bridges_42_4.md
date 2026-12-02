# Benchmark RENUVER — bridges_42_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1548 | 15.4% | 1.0000 | 1.0000 | 0.4048 | 0.4048 | 0.5763 | 0.5763 | 9.00 | 7.29 | +18.9% |
| 6 | 5381 | 4117 | 23.5% | 0.8800 | 0.8800 | 0.5238 | 0.5238 | 0.6567 | 0.6567 | 31.65 | 22.91 | +27.6% |
| 9 | 8961 | 6587 | 26.5% | 0.7586 | 0.7931 | 0.5238 | 0.5476 | 0.6197 | 0.6479 | 57.03 | 38.04 | +33.3% |
| 12 | 14711 | 10329 | 29.8% | 0.8000 | 0.8333 | 0.5714 | 0.5952 | 0.6667 | 0.6944 | 99.30 | 65.48 | +34.1% |
| 15 | 18844 | 13046 | 30.8% | 0.8065 | 0.8333 | 0.5952 | 0.5952 | 0.6849 | 0.6944 | 144.03 | 95.46 | +33.7% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
