# Benchmark RENUVER — restaurant_1037_4, tutte le soglie

Riepilogo dei confronti tra Σ (RFD originali) e Σ' (RFD potate). I report completi sono nelle cartelle `soglia_<n>/`.

| Soglia | Regole Σ | Regole Σ' | Riduzione | Precision Σ | Precision Σ' | Recall Σ | Recall Σ' | F1 Σ | F1 Σ' | Tempo Σ (s) | Tempo Σ' (s) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 25 | 21 | 16.0% | 0.6279 | 0.5429 | 0.0260 | 0.0183 | 0.0500 | 0.0354 | 9.56 | 7.50 | +21.6% |
| 6 | 124 | 79 | 36.3% | 0.7125 | 0.6933 | 0.0550 | 0.0501 | 0.1021 | 0.0935 | 42.51 | 16.64 | +60.9% |
| 9 | 445 | 268 | 39.8% | 0.7456 | 0.7339 | 0.0820 | 0.0771 | 0.1477 | 0.1396 | 128.17 | 53.61 | +58.2% |
| 12 | 1262 | 855 | 32.3% | 0.6593 | 0.6484 | 0.1736 | 0.1707 | 0.2748 | 0.2702 | 1178.90 | 839.56 | +28.8% |
| 15 | 1961 | 1310 | 33.2% | 0.4070 | 0.4033 | 0.1456 | 0.1427 | 0.2145 | 0.2108 | 2265.65 | 1536.28 | +32.2% |

## Lettura complessiva

Il pruning riduce il numero di RFD a tutte le soglie considerate. Le metriche di imputazione e i tempi delle singole soglie sono riportati nella tabella; le differenze non vanno lette come una relazione causale unica, perché ogni soglia ha un insieme di regole diverso e il JAR usa un processo Java nuovo per ogni esecuzione.
