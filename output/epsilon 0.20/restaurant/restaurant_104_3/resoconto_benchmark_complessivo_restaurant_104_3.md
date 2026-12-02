# Benchmark RENUVER — restaurant_104_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 15 | 40.0% | 0.6667 | 0.6667 | 0.0192 | 0.0192 | 0.0374 | 0.0374 | 8.90 | 7.19 | +19.1% |
| 6 | 124 | 73 | 41.1% | 0.8571 | 0.8571 | 0.0577 | 0.0577 | 0.1081 | 0.1081 | 50.29 | 41.29 | +17.9% |
| 9 | 445 | 252 | 43.4% | 0.9286 | 0.9286 | 0.1250 | 0.1250 | 0.2203 | 0.2203 | 83.63 | 66.86 | +20.0% |
| 12 | 1262 | 807 | 36.1% | 0.8148 | 0.8148 | 0.2115 | 0.2115 | 0.3359 | 0.3359 | 353.91 | 270.82 | +23.5% |
| 15 | 1961 | 1254 | 36.1% | 0.4857 | 0.4722 | 0.1635 | 0.1635 | 0.2446 | 0.2429 | 618.07 | 482.89 | +21.9% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
