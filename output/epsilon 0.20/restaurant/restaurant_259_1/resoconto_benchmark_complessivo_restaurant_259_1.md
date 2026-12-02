# Benchmark RENUVER — restaurant_259_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 20 | 20.0% | 0.6364 | 0.6364 | 0.0541 | 0.0541 | 0.0996 | 0.0996 | 12.24 | 10.76 | +12.1% |
| 6 | 124 | 70 | 43.5% | 0.7143 | 0.7143 | 0.1158 | 0.1158 | 0.1993 | 0.1993 | 59.18 | 22.99 | +61.2% |
| 9 | 445 | 250 | 43.8% | 0.7917 | 0.7917 | 0.1467 | 0.1467 | 0.2476 | 0.2476 | 135.98 | 46.21 | +66.0% |
| 12 | 1262 | 796 | 36.9% | 0.6628 | 0.6395 | 0.2201 | 0.2124 | 0.3304 | 0.3188 | 727.91 | 482.72 | +33.7% |
| 15 | 1961 | 1225 | 37.5% | 0.3100 | 0.2871 | 0.1197 | 0.1120 | 0.1727 | 0.1611 | 1241.00 | 647.56 | +47.8% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
