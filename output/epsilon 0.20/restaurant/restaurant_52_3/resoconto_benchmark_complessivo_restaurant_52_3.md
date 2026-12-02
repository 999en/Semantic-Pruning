# Benchmark RENUVER — restaurant_52_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 23 | 8.0% | 0.3333 | 0.3333 | 0.0192 | 0.0192 | 0.0364 | 0.0364 | 9.08 | 7.69 | +15.3% |
| 6 | 124 | 103 | 16.9% | 0.7500 | 0.7500 | 0.1154 | 0.1154 | 0.2000 | 0.2000 | 45.29 | 37.02 | +18.3% |
| 9 | 445 | 292 | 34.4% | 0.9000 | 0.9000 | 0.1731 | 0.1731 | 0.2903 | 0.2903 | 103.49 | 71.61 | +30.8% |
| 12 | 1262 | 906 | 28.2% | 0.7857 | 0.7857 | 0.2115 | 0.2115 | 0.3333 | 0.3333 | 298.74 | 248.37 | +16.9% |
| 15 | 1961 | 1357 | 30.8% | 0.2778 | 0.2778 | 0.0962 | 0.0962 | 0.1429 | 0.1429 | 419.67 | 359.55 | +14.3% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
