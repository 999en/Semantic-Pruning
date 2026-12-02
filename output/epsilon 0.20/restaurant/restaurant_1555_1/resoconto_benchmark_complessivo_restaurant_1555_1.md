# Benchmark RENUVER — restaurant_1555_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 21 | 16.0% | 0.6491 | 0.6491 | 0.0238 | 0.0238 | 0.0459 | 0.0459 | 9.06 | 7.71 | +14.9% |
| 6 | 124 | 71 | 42.7% | 0.6863 | 0.6800 | 0.0450 | 0.0437 | 0.0845 | 0.0822 | 40.50 | 13.54 | +66.6% |
| 9 | 445 | 278 | 37.5% | 0.7015 | 0.6767 | 0.0605 | 0.0579 | 0.1113 | 0.1066 | 129.66 | 53.39 | +58.8% |
| 12 | 1262 | 851 | 32.6% | 0.6477 | 0.6324 | 0.1537 | 0.1505 | 0.2484 | 0.2431 | 1189.82 | 807.42 | +32.1% |
| 15 | 1961 | 1282 | 34.6% | 0.4932 | 0.4902 | 0.1633 | 0.1608 | 0.2454 | 0.2421 | 2452.60 | 1540.10 | +37.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
