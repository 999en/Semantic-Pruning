# Benchmark RENUVER — glass_43_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 5763 | 3357 | 41.7% | 0.6875 | 0.6875 | 0.2558 | 0.2558 | 0.3729 | 0.3729 | 21.11 | 16.08 | +23.8% |
| 15 | 27445 | 12092 | 55.9% | 0.6875 | 0.6875 | 0.2558 | 0.2558 | 0.3729 | 0.3729 | 29.55 | 24.64 | +16.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
