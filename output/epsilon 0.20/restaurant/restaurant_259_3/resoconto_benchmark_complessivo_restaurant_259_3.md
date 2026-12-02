# Benchmark RENUVER — restaurant_259_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 20 | 20.0% | 0.8667 | 0.8667 | 0.0502 | 0.0502 | 0.0949 | 0.0949 | 8.84 | 8.03 | +9.2% |
| 6 | 124 | 71 | 42.7% | 0.8286 | 0.8286 | 0.1120 | 0.1120 | 0.1973 | 0.1973 | 42.96 | 15.25 | +64.5% |
| 9 | 445 | 273 | 38.7% | 0.8919 | 0.8919 | 0.1274 | 0.1274 | 0.2230 | 0.2230 | 93.39 | 36.80 | +60.6% |
| 12 | 1262 | 828 | 34.4% | 0.8088 | 0.8088 | 0.2124 | 0.2124 | 0.3364 | 0.3364 | 554.74 | 402.23 | +27.5% |
| 15 | 1961 | 1267 | 35.4% | 0.3494 | 0.3571 | 0.1120 | 0.1158 | 0.1696 | 0.1749 | 1196.12 | 752.35 | +37.1% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
