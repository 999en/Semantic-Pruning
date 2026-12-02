# Benchmark RENUVER — restaurant_518_1, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 21 | 16.0% | 0.8889 | 0.8889 | 0.0463 | 0.0463 | 0.0881 | 0.0881 | 11.26 | 10.25 | +9.0% |
| 6 | 124 | 68 | 45.2% | 0.8261 | 0.8209 | 0.1100 | 0.1062 | 0.1942 | 0.1880 | 57.06 | 24.37 | +57.3% |
| 9 | 445 | 288 | 35.3% | 0.9186 | 0.9186 | 0.1525 | 0.1525 | 0.2616 | 0.2616 | 156.73 | 76.72 | +51.0% |
| 12 | 1262 | 847 | 32.9% | 0.7357 | 0.7338 | 0.1988 | 0.1969 | 0.3131 | 0.3105 | 1166.14 | 864.34 | +25.9% |
| 15 | 1961 | 1295 | 34.0% | 0.3444 | 0.3333 | 0.1197 | 0.1158 | 0.1777 | 0.1719 | 1960.74 | 1345.12 | +31.4% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
