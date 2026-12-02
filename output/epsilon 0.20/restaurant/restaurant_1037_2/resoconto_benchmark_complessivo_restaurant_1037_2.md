# Benchmark RENUVER — restaurant_1037_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 22 | 12.0% | 0.6364 | 0.6279 | 0.0270 | 0.0260 | 0.0518 | 0.0500 | 9.38 | 7.81 | +16.7% |
| 6 | 124 | 84 | 32.3% | 0.7475 | 0.7423 | 0.0714 | 0.0694 | 0.1303 | 0.1270 | 44.94 | 17.31 | +61.5% |
| 9 | 445 | 295 | 33.7% | 0.7419 | 0.7403 | 0.1109 | 0.1099 | 0.1930 | 0.1914 | 147.31 | 68.66 | +53.4% |
| 12 | 1262 | 882 | 30.1% | 0.6721 | 0.6656 | 0.1996 | 0.1977 | 0.3078 | 0.3048 | 1202.64 | 840.34 | +30.1% |
| 15 | 1961 | 1344 | 31.5% | 0.4327 | 0.4271 | 0.1581 | 0.1553 | 0.2316 | 0.2277 | 2216.48 | 1522.69 | +31.3% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
