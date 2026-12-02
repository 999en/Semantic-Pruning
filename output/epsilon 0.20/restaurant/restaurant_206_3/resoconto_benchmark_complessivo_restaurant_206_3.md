# Benchmark RENUVER — restaurant_206_3, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 23 | 8.0% | 0.8947 | 0.8947 | 0.0825 | 0.0825 | 0.1511 | 0.1511 | 10.74 | 9.65 | +10.2% |
| 6 | 124 | 84 | 32.3% | 0.8857 | 0.8857 | 0.1505 | 0.1505 | 0.2573 | 0.2573 | 54.68 | 24.21 | +55.7% |
| 9 | 445 | 291 | 34.6% | 0.8667 | 0.8667 | 0.1893 | 0.1893 | 0.3108 | 0.3108 | 132.93 | 49.66 | +62.6% |
| 12 | 1262 | 863 | 31.6% | 0.7101 | 0.7101 | 0.2379 | 0.2379 | 0.3564 | 0.3564 | 622.41 | 416.75 | +33.0% |
| 15 | 1961 | 1316 | 32.9% | 0.3855 | 0.3810 | 0.1553 | 0.1553 | 0.2215 | 0.2207 | 1043.32 | 695.00 | +33.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
