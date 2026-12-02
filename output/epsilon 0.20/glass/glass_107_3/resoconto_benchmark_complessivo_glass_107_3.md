# Benchmark RENUVER — glass_107_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1511 | 1285 | 15.0% | 0.6316 | 0.6316 | 0.1121 | 0.1121 | 0.1905 | 0.1905 | 3.71 | 3.37 | +9.3% |
| 6 | 5763 | 4092 | 29.0% | 0.6316 | 0.6316 | 0.1121 | 0.1121 | 0.1905 | 0.1905 | 8.48 | 7.08 | +16.5% |
| 9 | 11648 | 7359 | 36.8% | 0.6316 | 0.6316 | 0.1121 | 0.1121 | 0.1905 | 0.1905 | 13.66 | 10.52 | +23.0% |
| 12 | 18747 | 10495 | 44.0% | 0.6316 | 0.6316 | 0.1121 | 0.1121 | 0.1905 | 0.1905 | 18.69 | 13.85 | +25.9% |
| 15 | 27445 | 14009 | 49.0% | 0.6316 | 0.6316 | 0.1121 | 0.1121 | 0.1905 | 0.1905 | 23.81 | 17.48 | +26.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
