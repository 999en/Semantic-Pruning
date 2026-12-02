# Benchmark RENUVER — glass_43_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 5763 | 3614 | 37.3% | 0.6429 | 0.6429 | 0.2093 | 0.2093 | 0.3158 | 0.3158 | 20.12 | 13.64 | +32.2% |
| 15 | 27445 | 13129 | 52.2% | 0.6429 | 0.6429 | 0.2093 | 0.2093 | 0.3158 | 0.3158 | 35.90 | 23.83 | +33.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
