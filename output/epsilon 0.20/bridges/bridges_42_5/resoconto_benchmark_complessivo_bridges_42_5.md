# Benchmark RENUVER — bridges_42_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1830 | 1585 | 13.4% | 1.0000 | 1.0000 | 0.4286 | 0.4286 | 0.6000 | 0.6000 | 10.51 | 9.38 | +10.8% |
| 6 | 5381 | 4603 | 14.5% | 0.9545 | 0.9500 | 0.5000 | 0.4524 | 0.6562 | 0.6129 | 32.08 | 27.54 | +14.1% |
| 9 | 8961 | 7414 | 17.3% | 0.8800 | 0.8800 | 0.5238 | 0.5238 | 0.6567 | 0.6567 | 60.72 | 54.17 | +10.8% |
| 12 | 14711 | 12144 | 17.4% | 0.8800 | 0.8800 | 0.5238 | 0.5238 | 0.6567 | 0.6567 | 103.00 | 90.62 | +12.0% |
| 15 | 18844 | 15313 | 18.7% | 0.9259 | 0.9259 | 0.5952 | 0.5952 | 0.7246 | 0.7246 | 171.26 | 146.53 | +14.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
