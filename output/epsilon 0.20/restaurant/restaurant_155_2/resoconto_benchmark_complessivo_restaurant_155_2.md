# Benchmark RENUVER — restaurant_155_2, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 15 | 40.0% | 0.5385 | 0.5385 | 0.0452 | 0.0452 | 0.0833 | 0.0833 | 9.16 | 8.09 | +11.7% |
| 6 | 124 | 51 | 58.9% | 0.7308 | 0.6250 | 0.1226 | 0.0968 | 0.2099 | 0.1676 | 43.58 | 14.52 | +66.7% |
| 9 | 445 | 206 | 53.7% | 0.7812 | 0.7812 | 0.1613 | 0.1613 | 0.2674 | 0.2674 | 89.89 | 28.46 | +68.3% |
| 12 | 1262 | 724 | 42.6% | 0.7021 | 0.6383 | 0.2129 | 0.1935 | 0.3267 | 0.2970 | 369.05 | 212.62 | +42.4% |
| 15 | 1961 | 1097 | 44.1% | 0.3438 | 0.3077 | 0.1419 | 0.1290 | 0.2009 | 0.1818 | 637.69 | 345.08 | +45.9% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
