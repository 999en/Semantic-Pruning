# Benchmark RENUVER — restaurant_155_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 124 | 46 | 62.9% | 0.7308 | 0.6087 | 0.1226 | 0.0903 | 0.2099 | 0.1573 | 62.56 | 26.44 | +57.7% |
| 15 | 1961 | 882 | 55.0% | 0.3438 | 0.3030 | 0.1419 | 0.1290 | 0.2009 | 0.1810 | 971.01 | 446.11 | +54.1% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
