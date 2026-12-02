# Benchmark RENUVER — restaurant_104_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 22 | 12.0% | 1.0000 | 1.0000 | 0.0865 | 0.0865 | 0.1593 | 0.1593 | 11.12 | 7.73 | +30.5% |
| 6 | 124 | 95 | 23.4% | 0.9412 | 0.9412 | 0.1538 | 0.1538 | 0.2645 | 0.2645 | 48.15 | 27.44 | +43.0% |
| 9 | 445 | 314 | 29.4% | 1.0000 | 1.0000 | 0.2019 | 0.2019 | 0.3360 | 0.3360 | 98.96 | 43.60 | +55.9% |
| 12 | 1262 | 905 | 28.3% | 0.7647 | 0.7941 | 0.2500 | 0.2596 | 0.3768 | 0.3913 | 363.11 | 227.62 | +37.3% |
| 15 | 1961 | 1359 | 30.7% | 0.3404 | 0.3556 | 0.1538 | 0.1538 | 0.2119 | 0.2148 | 658.78 | 409.67 | +37.8% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
