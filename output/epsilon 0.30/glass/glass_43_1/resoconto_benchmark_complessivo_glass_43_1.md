# Benchmark RENUVER — glass_43_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 5763 | 3806 | 34.0% | 0.8235 | 0.8235 | 0.3256 | 0.3256 | 0.4667 | 0.4667 | 13.35 | 10.68 | +20.0% |
| 15 | 27445 | 12787 | 53.4% | 0.8235 | 0.8235 | 0.3256 | 0.3256 | 0.4667 | 0.4667 | 34.82 | 31.73 | +8.9% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
