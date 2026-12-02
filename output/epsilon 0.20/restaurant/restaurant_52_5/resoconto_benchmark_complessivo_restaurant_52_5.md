# Benchmark RENUVER — restaurant_52_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 22 | 12.0% | 0.7500 | 0.7500 | 0.0577 | 0.0577 | 0.1071 | 0.1071 | 8.80 | 6.95 | +21.0% |
| 6 | 124 | 98 | 21.0% | 0.8889 | 0.8889 | 0.1538 | 0.1538 | 0.2623 | 0.2623 | 44.06 | 9.94 | +77.4% |
| 9 | 445 | 318 | 28.5% | 1.0000 | 1.0000 | 0.1538 | 0.1538 | 0.2667 | 0.2667 | 79.88 | 21.63 | +72.9% |
| 12 | 1262 | 835 | 33.8% | 0.8571 | 0.8571 | 0.2308 | 0.2308 | 0.3636 | 0.3636 | 298.44 | 162.48 | +45.6% |
| 15 | 1961 | 1284 | 34.5% | 0.3889 | 0.3889 | 0.1346 | 0.1346 | 0.2000 | 0.2000 | 468.21 | 250.18 | +46.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
