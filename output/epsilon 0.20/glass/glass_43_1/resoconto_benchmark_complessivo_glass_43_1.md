# Benchmark RENUVER — glass_43_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1290 | 14.6% | 0.8125 | 0.8125 | 0.3023 | 0.3023 | 0.4407 | 0.4407 | 3.31 | 2.97 | +10.4% |
| 6 | 5763 | 3994 | 30.7% | 0.8235 | 0.8235 | 0.3256 | 0.3256 | 0.4667 | 0.4667 | 7.69 | 6.46 | +16.0% |
| 9 | 11648 | 7062 | 39.4% | 0.8235 | 0.8235 | 0.3256 | 0.3256 | 0.4667 | 0.4667 | 11.27 | 9.06 | +19.6% |
| 12 | 18747 | 10254 | 45.3% | 0.8235 | 0.8235 | 0.3256 | 0.3256 | 0.4667 | 0.4667 | 14.20 | 11.06 | +22.1% |
| 15 | 27445 | 13882 | 49.4% | 0.8235 | 0.8235 | 0.3256 | 0.3256 | 0.4667 | 0.4667 | 17.15 | 13.05 | +23.9% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
