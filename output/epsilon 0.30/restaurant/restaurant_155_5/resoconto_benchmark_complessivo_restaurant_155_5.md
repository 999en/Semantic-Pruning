# Benchmark RENUVER — restaurant_155_5, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 124 | 74 | 40.3% | 0.7143 | 0.6842 | 0.0968 | 0.0839 | 0.1705 | 0.1494 | 77.18 | 31.06 | +59.8% |
| 15 | 1961 | 1052 | 46.4% | 0.3188 | 0.3030 | 0.1419 | 0.1290 | 0.1964 | 0.1810 | 1464.61 | 693.58 | +52.6% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
