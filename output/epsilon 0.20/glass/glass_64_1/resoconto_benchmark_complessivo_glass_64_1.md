# Benchmark RENUVER — glass_64_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1112 | 26.4% | 0.4118 | 0.4118 | 0.1094 | 0.1094 | 0.1728 | 0.1728 | 3.68 | 3.24 | +12.1% |
| 6 | 5763 | 3409 | 40.8% | 0.4706 | 0.4706 | 0.1250 | 0.1250 | 0.1975 | 0.1975 | 8.41 | 6.20 | +26.3% |
| 9 | 11648 | 5949 | 48.9% | 0.5294 | 0.5294 | 0.1406 | 0.1406 | 0.2222 | 0.2222 | 12.56 | 8.67 | +31.0% |
| 12 | 18747 | 8526 | 54.5% | 0.5294 | 0.5294 | 0.1406 | 0.1406 | 0.2222 | 0.2222 | 16.91 | 11.31 | +33.1% |
| 15 | 27445 | 11477 | 58.2% | 0.5294 | 0.5294 | 0.1406 | 0.1406 | 0.2222 | 0.2222 | 21.40 | 14.26 | +33.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
