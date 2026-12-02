# Benchmark RENUVER — restaurant_52_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 18 | 28.0% | 1.0000 | 1.0000 | 0.0192 | 0.0192 | 0.0377 | 0.0377 | 8.88 | 5.19 | +41.5% |
| 6 | 124 | 71 | 42.7% | 0.8571 | 0.8571 | 0.1154 | 0.1154 | 0.2034 | 0.2034 | 44.20 | 6.26 | +85.8% |
| 9 | 445 | 232 | 47.9% | 0.8333 | 0.8333 | 0.1923 | 0.1923 | 0.3125 | 0.3125 | 80.36 | 11.35 | +85.9% |
| 12 | 1262 | 730 | 42.2% | 0.7778 | 0.7778 | 0.2692 | 0.2692 | 0.4000 | 0.4000 | 220.64 | 88.50 | +59.9% |
| 15 | 1961 | 1128 | 42.5% | 0.2083 | 0.2174 | 0.0962 | 0.0962 | 0.1316 | 0.1333 | 348.18 | 151.85 | +56.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
